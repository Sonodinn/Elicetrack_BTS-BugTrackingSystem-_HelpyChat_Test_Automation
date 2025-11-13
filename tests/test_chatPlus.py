import os
import pytest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from pathlib import Path
from src.pages.login_page import LoginPage
from src.pages.main_page import MainPage
from src.pages.chat_page import ChatPage
from src.utils import locator
# 테스트페이지: https://qaproject.elice.io/ai-helpy-chat

class TestPlusMenuCancel:
    def test_chatplus_menu_cancel(self, driver_browser):
        wait = WebDriverWait(driver_browser, 10)
        chat_page = ChatPage(driver_browser)

        chat_page.chatplus_plus_btn_click()

        menu_names = ["이미지 생성", "심층 조사", "구글 검색", "퀴즈 생성", "PPT 생성"]

        for idx, menu_text in enumerate(menu_names):
            # 메뉴 클릭
            menu_item = wait.until(
                EC.element_to_be_clickable((By.XPATH, f'//span[contains(text(),"{menu_text}")]'))
            )
            time.sleep(0.3)
            menu_item.click()
            selected_menu = wait.until(
                EC.presence_of_element_located((By.CLASS_NAME, "css-1b181kx"))
            )
            assert selected_menu.is_displayed(), f"❌ 메뉴 '{menu_text}' 선택 후 표시되지 않음"

            # 마우스 오버 + X 버튼 클릭
            chat_page.chatplus_x_btn_click()

            canceled = driver_browser.find_elements(By.CLASS_NAME, "css-1b181kx")
            assert len(canceled) == 0, f"❌ 메뉴 '{menu_text}' 취소 실패 (아직 화면에 남아 있음)"

            # 마지막 메뉴 아니면 버튼 클릭
            if idx < len(menu_names) - 1:
                chat_page.chatplus_plus_btn_click()

# TC-081 ~ TC-084
class TestPlusFileUpload:
    def test_chatplus_upload(self, driver_browser):
        chat_page = ChatPage(driver_browser)
        # 파일 경로 준비
        base_dir = os.path.dirname(__file__)
        file_name = "test_upload_file.txt"
        file_path = os.path.abspath(os.path.join(base_dir, "../src/resource", file_name))
        print(file_path)

        assert os.path.exists(file_path), f"❌ 파일이 존재하지 않습니다: {file_path}"

        wait = WebDriverWait(driver_browser, 15)

        # 1) input[type=file] 찾기 (attachments 내부 또는 전역에서 찾음)
        # 먼저 attachments 내부의 input을 시도하고, 없으면 전체 문서에서 input[type='file'] 탐색
        try:
            file_input = wait.until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "#attachments input[type='file']"))
                )
        except Exception:
            file_input = wait.until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='file']"))
                )

        # 2) 숨겨져 있으면 노출 (일부 환경에서 숨김 상태이면 send_keys 실패)
        try:
            if not file_input.is_displayed():
                driver_browser.execute_script(
                    "arguments[0].style.display='block'; arguments[0].style.visibility='visible'; arguments[0].style.opacity=1;",
                    file_input
                )
        except Exception:
            pass

        # 3) 파일 경로 전송 (이 동작이 시스템 파일 다이얼로그에서 파일 선택 후 '열기'를 누르는 것과 동일한 결과)
        file_input.send_keys(file_path)
        time.sleep(1)

        # 4) attachments 영역에 업로드된 항목(파일명)이 나타날 때까지 대기
        uploaded_item_selector = "#attachments .relative span.truncate"
        WebDriverWait(driver_browser, 10).until(
            EC.text_to_be_present_in_element((By.CSS_SELECTOR, uploaded_item_selector), file_name)
        )

        # 확인용: 실제 텍스트을 읽고 검증
        uploaded_el = driver_browser.find_element(By.CSS_SELECTOR, uploaded_item_selector)
        uploaded_text = uploaded_el.text.strip()
        assert file_name in uploaded_text, f"❌ 화면에 업로드된 파일명 없음 (text='{uploaded_text}')"

        WebDriverWait(driver_browser, 10).until(
            EC.element_to_be_clickable((locator.CHAT_TEXTAREA))
        ).send_keys("해당 파일 확인 후 한글로 답변 줘")

        chat_page.chatplus_submit_btn_click()

        # 5) 전송 결과 확인: 채팅 메시지 리스트에 업로드된 파일명이 보이는지 확인
        def file_appears_in_chat(driver):
            elems = driver.find_elements(By.XPATH, f"//*[contains(text(), '{file_name}')]")
            return len(elems) > 0

        WebDriverWait(driver_browser, 15).until(file_appears_in_chat)

        # 최종 검사: 하나 이상의 요소가 실제로 존재함을 assert
        found = driver_browser.find_elements(By.XPATH, f"//*[contains(text(), '{file_name}')]")
        assert len(found) > 0, "❌ 전송 후 채팅 영역에서 업로드 파일명 못찾음"

# TC-085 ~ TC-087
class TestPlusCreateImage:
    def test_chatplus_click_image(self, driver_browser):  
        wait = WebDriverWait(driver_browser, 60) 
        chat_page = ChatPage(driver_browser)

        chat_page.chatplus_plus_btn_click()

        new_image_btn = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "[data-testid='imageIcon']"))
        )
        new_image_btn.click()

        wait.until(
            EC.element_to_be_clickable((locator.CHAT_TEXTAREA))
        ).send_keys("아기 사자 그려줘")
        chat_page.chatplus_submit_btn_click()

        ''' 답변 수신 후 해당 이미지 클릭 '''
        def last_image_clickable(driver):
            images = driver.find_elements(By.CSS_SELECTOR, "[class*='max-w-[300px]']")
            if images:
                return images[-1]
            return False

        last_img = wait.until(last_image_clickable)
        assert last_img.is_displayed(), "❌ 생성된 이미지 화면에 미제공"

        last_img.click()

        close_btn = wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "[aria-label*='Close']"))
        )
        assert close_btn.is_displayed(), "❌ 이미지 상세 화면 이동 안됨"

        close_btn.click()
        wait.until(EC.invisibility_of_element_located((By.CSS_SELECTOR, "[aria-label*='Close']")))
        assert not driver_browser.find_elements(By.CSS_SELECTOR, "[aria-label*='Close']"), "❌ 닫기 버튼 동작 안됨"

# TC-088 ~ TC-091
class TestPlusDeepDive:
    def deep_dive(self, driver_browser):
        wait = WebDriverWait(driver_browser, 30)
        chat_page = ChatPage(driver_browser)
        chat_page.chatplus_plus_btn_click()

        deep_button = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "[data-testid='book-open-coverIcon']"))
        )
        deep_button.click()

        wait.until(
            EC.element_to_be_clickable(locator.CHAT_TEXTAREA)
        ).send_keys("대한민국의 커피 선호도를 조사해줘")

        chat_page.chatplus_submit_btn_click()

        deep_action_btn = wait.until(
            EC.presence_of_all_elements_located((By.XPATH, "//button[text()='취소' or text()='시작']"))
        )
        assert deep_action_btn, "❌ 심층 조사 답변 수신 실패 (취소/시작 버튼 없음)"

    def test_chatplus_deep_click(self, driver_browser):
        self.deep_dive(driver_browser)

    def test_chatplus_deep_cancel(self, driver_browser):
        wait = WebDriverWait(driver_browser, 30)
        deep_cancel = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[text()='취소']"))
        )
        driver_browser.execute_script("arguments[0].scrollIntoView({block: 'center'});", deep_cancel)
        deep_cancel.click()
        
        wait.until(EC.invisibility_of_element_located((By.XPATH, "//button[text()='취소']")))
        assert not driver_browser.find_elements(By.XPATH, "//button[text()='취소']"), "❌ 취소 버튼 클릭 실패"
    
    def test_chatplus_deep_start(self, driver_browser):
        wait = WebDriverWait(driver_browser, 30)
        self.deep_dive(driver_browser)

        deep_start_btn = wait.until(
            EC.element_to_be_clickable((By.CLASS_NAME, "bg-primary"))
        )
        # ((By.XPATH, "//button[contains(text(),'시작')]"))
        driver_browser.execute_script("arguments[0].scrollIntoView({block: 'center'});", deep_start_btn)
        deep_start_btn.click()

        wait.until(EC.invisibility_of_element_located((By.CLASS_NAME, "bg-primary")))
        assert not driver_browser.find_elements(By.CLASS_NAME, "bg-primary"), "❌ 시작 버튼 클릭 실패"

# TC-092 ~ TC-094
class TestPlusGoogleSearch:
    def test_chatplus_googlesearch(self, driver_browser):
        chat_page = ChatPage(driver_browser)
        wait = WebDriverWait(driver_browser, 30)

        chat_page.chatplus_plus_btn_click()

        google_search_btn = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//span[text()='구글 검색']"))
        )
        google_search_btn.click()
        
        wait.until(
            EC.element_to_be_clickable((locator.CHAT_TEXTAREA))
        ).send_keys("하코다테 추천 여행지 검색해줘")
        chat_page.chatplus_submit_btn_click()

        user_msg = wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "[data-step-type='user_message']"))
        )
        assert user_msg.is_displayed(), "❌ 메시지 전송 실패"

        answer = chat_page.wait_for_answer()
        assert len(answer) > 0, "❌ 구글 검색 응답 실패"
        # assert any(keyword in answer for keyword in ["하코다테", "여행", "추천"]), f"❌ 구글 검색 답변 잘못됨 : {answer[:100]}..."
        
# TC-095 ~ TC-097
class TestPlusQuiz:
    def test_chatplus_quiz(self, driver_browser):        
        chat_page = ChatPage(driver_browser)
        wait = WebDriverWait(driver_browser, 30)

        chat_page.chatplus_plus_btn_click()

        quizBtn = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "[data-testid='square-questionIcon']"))
        )
        quizBtn.click()

        wait.until(
            EC.element_to_be_clickable((locator.CHAT_TEXTAREA))
        ).send_keys("유재석에 대한 퀴즈 만들어줘")
        chat_page.chatplus_submit_btn_click()

        user_msg = wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "[data-step-type='user_message']"))
        )
        assert user_msg.is_displayed(), "❌ 메시지 전송 실패"
        
        answer = chat_page.wait_for_answer(min_length=10, timeout=30)
        assert len(answer) > 0, "❌ 퀴즈 답변 수신 실패"
        # assert any(keyword in answer for keyword in ["퀴즈", "해설"]), f"❌ 퀴즈 관련 응답 아님: {answer[:100]}..."

# TC-098 ~ TC-101
class TestPlusPPT:
    def test_chatplus_ppt(self, driver_browser):
        chat_page = ChatPage(driver_browser)
        wait = WebDriverWait(driver_browser, 30)

        chat_page.chatplus_plus_btn_click()

        pptBtn = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, '[data-testid="presentation-screenIcon"]'))
        )
        pptBtn.click()
        
        wait.until(
            EC.element_to_be_clickable((locator.CHAT_TEXTAREA))
        ).send_keys("순창 고추장 소개 PPT 만들어줘")
        chat_page.chatplus_submit_btn_click()

        user_msg = wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "[data-step-type='user_message']"))
        )
        assert user_msg.is_displayed(), "❌ 메시지 전송 실패"

    def test_chatplus_ppt_cancel(self, driver_browser):
        ppt_cancel = WebDriverWait(driver_browser, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//button[text()='취소']"))
        )
        driver_browser.execute_script("arguments[0].scrollIntoView({block: 'center'});", ppt_cancel)
        ppt_cancel.click()

        WebDriverWait(driver_browser, 10).until(
            EC.invisibility_of_element_located((By.XPATH, "//button[text()='취소']"))
        )
        assert not driver_browser.find_elements(By.XPATH, "//button[text()='취소']"), "❌ 취소 버튼 클릭 실패"

    def test_chatplus_ppt_start(self, driver_browser):
        self.test_chatplus_ppt(driver_browser)
        # chat_page = ChatPage(driver_browser)

        ppt_start_btn = WebDriverWait(driver_browser, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'생성')]"))
        )

        driver_browser.execute_script("arguments[0].scrollIntoView({block: 'center'});", ppt_start_btn)
        ppt_start_btn.click()

        WebDriverWait(driver_browser, 10).until(
            EC.invisibility_of_element_located((By.XPATH, "//button[contains(text(), '생성')]"))
        )
        buttons = driver_browser.find_elements(By.XPATH, "//button[contains(text(),'생성')]")
        assert len(buttons) == 0, "❌ PPT 생성 버튼 유지됨"