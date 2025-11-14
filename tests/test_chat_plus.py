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
from src.pages.chat_plus_page import ChatPage
from src.utils import locator
# 테스트페이지: https://qaproject.elice.io/ai-helpy-chat

# 병렬 실행 가능 pytest -v -n tests/~ ?
@pytest.mark.parametrize("menu_text", ["이미지 생성", "심층 조사", "구글 검색", "퀴즈 생성", "PPT 생성"])
class TestPlusMenuCancel:
    def test_chatplus_menu_cancel(self, chat_page, driver_browser, menu_text):
        wait = WebDriverWait(driver_browser, 5)

        chat_page.chatplus_plus_btn_click()

        # menu_names = ["이미지 생성", "심층 조사", "구글 검색", "퀴즈 생성", "PPT 생성"]

        menu_item = wait.until(
            EC.element_to_be_clickable((By.XPATH, f'//span[contains(text(),"{menu_text}")]'))
        )
        driver_browser.execute_script("arguments[0].click();", menu_item)
            # time.sleep(0.3)
            # menu_item.click()
        selected_menu = wait.until(
                # EC.presence_of_element_located((By.CLASS_NAME, "css-1b181kx"))
            EC.visibility_of_element_located((By.CLASS_NAME, "css-1b181kx"))
        )
        assert selected_menu.is_displayed(), f"❌ 메뉴 '{menu_text}' 선택 후 표시되지 않음"

        # 마우스 오버 + X 버튼 클릭
        chat_page.chatplus_x_btn_click()

        wait.until(EC.invisibility_of_element_located((By.CLASS_NAME, "css-1b181kx")))
        canceled = driver_browser.find_elements(By.CLASS_NAME, "css-1b181kx")
        assert len(canceled) == 0, f"❌ 메뉴 '{menu_text}' 취소 실패 (아직 화면에 남아 있음)"

        # 마지막 메뉴 아니면 버튼 클릭
        # if idx < len(menu_names) - 1:
        #     chat_page.chatplus_plus_btn_click()

# TC-081 ~ TC-084
@pytest.mark.parametrize("file_name, should_error",
    [
        ("test_zip.zip", True),
        ("test_upload_file.txt", False)
    ]
)
class TestPlusFileUpload:

    def test_chatplus_upload(self, chat_page, driver_browser, file_name, should_error):

        base_dir = os.path.dirname(__file__)
        file_path = os.path.abspath(os.path.join(base_dir, "../src/resource", file_name))
        assert os.path.exists(file_path), f"❌ 파일 없음: {file_path}"

        # input 찾기
        file_input = chat_page.get_visible_file_input()
        assert file_input is not None, "❌ 파일 input 요소를 찾지 못했습니다."

        # 파일 업로드
        file_input.send_keys(file_path)
        time.sleep(0.5)

        # ❌ 실패 케이스
        if should_error:
            msg = chat_page.wait_error_toast()
            assert msg is not None, "❌ 에러 토스트가 표시되지 않았습니다."
            assert "File type must be one of" in msg
            print("ZIP 업로드 에러 메시지 확인:", msg)
            # 이후 txt 파일 send_keys 시, zip 파일을 같이 입력하기 떄문에 초기화
            driver_browser.execute_script("arguments[0].value = '';", file_input)
            return

        # ⭕ 정상 케이스
        uploaded_el = chat_page.get_uploaded_file_element(file_name)
        assert uploaded_el is not None, "❌ 업로드된 파일명이 attachments 영역에 나타나지 않음."
        assert file_name in uploaded_el.text

        # 메시지 입력 후 전송
        textarea = driver_browser.find_element(*locator.CHAT_TEXTAREA)
        textarea.send_keys("파일 확인 후 답변해줘")
        chat_page.chatplus_submit_btn_click()

        # 채팅창 파일명 확인
        WebDriverWait(driver_browser, 10).until(
            lambda d: len(d.find_elements(By.XPATH, f"//*[contains(text(), '{file_name}')]")) > 0
        )

# TC-085 ~ TC-087
class TestPlusCreateImage:
    def test_chatplus_click_image(self, chat_page, driver_browser):  
        wait = WebDriverWait(driver_browser, 60) 

        chat_page.chatplus_plus_menu_click("imageIcon")
        chat_page.chatplus_send_message("아기 호랑이 그려줘")

        chat_page.wait_for_answer(min_length=5, timeout=60)

        # 이미지가 DOM에 추가될 때까지 기다림
        images = wait.until(
            EC.presence_of_all_elements_located((By.CSS_SELECTOR, "[class*='max-w-[300px]']"))
        )

        # 실제로 보이는 상태가 될 때까지 추가 대기
        last_img = images[-1]
        for _ in range(15):  # 최대 30초 동안 폴링
            if last_img.is_displayed():
                break
            time.sleep(0.5)
        else:
            raise AssertionError("❌ 이미지 요소가 미표시 (렌더링 지연 가능성)")

        driver_browser.execute_script("arguments[0].scrollIntoView({block: 'center'});", last_img)
        assert last_img.is_displayed(), "❌ 생성된 이미지 화면에 미제공"

        last_img.click()

        close_btn = wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "[aria-label*='Close']"))
        )
        assert close_btn.is_displayed(), "❌ 이미지 상세 화면 이동 안됨"

        close_btn.click()
        wait.until(EC.invisibility_of_element_located((By.CSS_SELECTOR, "[aria-label*='Close']")))
        assert not driver_browser.find_elements(By.CSS_SELECTOR, "[aria-label*='Close']"), "❌ 닫기 버튼 동작 안됨"

        chat_page.new_chat_btn_click()

# TC-088 ~ TC-091
# class TestPlusDeepDive:
    def deep_dive(self, chat_page, driver_browser):
        wait = WebDriverWait(driver_browser, 60)

        chat_page.chatplus_plus_menu_click("book-open-coverIcon")
        chat_page.chatplus_send_message("대한민국의 커피 선호도를 조사해줘")
        chat_page.wait_for_answer(min_length=20, timeout=60)
        
        deep_action_btn = wait.until(
            EC.presence_of_all_elements_located((By.XPATH, "//button[text()='취소' or text()='시작']"))
        )
        assert deep_action_btn, "❌ 심층 조사 답변 수신 실패 (취소/시작 버튼 없음)"
        return deep_action_btn

    def test_chatplus_deep_click(self, chat_page, driver_browser):
        self.deep_dive(chat_page, driver_browser)

    def test_chatplus_deep_cancel(self, driver_browser):
        wait = WebDriverWait(driver_browser, 40)
        deep_cancel = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[text()='취소']"))
        )
        driver_browser.execute_script("arguments[0].scrollIntoView({block: 'center'});", deep_cancel)
        deep_cancel.click()
        
        wait.until(EC.invisibility_of_element_located((By.XPATH, "//button[text()='취소']")))
        assert not driver_browser.find_elements(By.XPATH, "//button[text()='취소']"), "❌ 취소 버튼 클릭 실패"
    
    def test_chatplus_deep_start(self, chat_page, driver_browser):
        wait = WebDriverWait(driver_browser, 40)
        self.deep_dive(chat_page, driver_browser)

        deep_start_btn = wait.until(
            EC.element_to_be_clickable((By.CLASS_NAME, "bg-primary"))
        )
        # ((By.XPATH, "//button[contains(text(),'시작')]"))
        driver_browser.execute_script("arguments[0].scrollIntoView({block: 'center'});", deep_start_btn)
        deep_start_btn.click()

        wait.until(EC.invisibility_of_element_located((By.CLASS_NAME, "bg-primary")))
        assert not driver_browser.find_elements(By.CLASS_NAME, "bg-primary"), "❌ 시작 버튼 클릭 실패"

        chat_page.new_chat_btn_click()

# TC-092 ~ TC-094
# class TestPlusGoogleSearch:
    def test_chatplus_googlesearch(self, chat_page, driver_browser):
        wait = WebDriverWait(driver_browser, 30)

        # chat_page.chatplus_plus_menu_click()
        chat_page.chatplus_plus_btn_click()
        google_search_btn = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//span[text()='구글 검색']"))
        )
        google_search_btn.click()

        chat_page.chatplus_send_message("서울 겨울 여행 코스 검색해줘 한글로")

        user_msg = wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "[data-step-type='user_message']"))
        )
        assert user_msg.is_displayed(), "❌ 메시지 전송 실패"

        answer = chat_page.wait_for_answer()
        assert len(answer) > 0, "❌ 구글 검색 응답 실패"
        # assert any(keyword in answer for keyword in ["하코다테", "여행", "추천"]), f"❌ 구글 검색 답변 잘못됨 : {answer[:100]}..."
        chat_page.new_chat_btn_click()
        
# TC-095 ~ TC-097
# class TestPlusQuiz:
    def test_chatplus_quiz(self, chat_page, driver_browser): 
        wait = WebDriverWait(driver_browser, 30)

        chat_page.chatplus_plus_menu_click("square-questionIcon")
        chat_page.chatplus_send_message("유재석에 대한 퀴즈 만들어줘")

        user_msg = wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "[data-step-type='user_message']"))
        )
        assert user_msg.is_displayed(), "❌ 메시지 전송 실패"
        
        answer = chat_page.wait_for_answer(min_length=10, timeout=30)
        assert len(answer) > 0, "❌ 퀴즈 답변 수신 실패"
        # assert any(keyword in answer for keyword in ["퀴즈", "해설"]), f"❌ 퀴즈 관련 응답 아님: {answer[:100]}..."
        chat_page.new_chat_btn_click()

# TC-098 ~ TC-101
# class TestPlusPPT:
    def send_chatplus_message(self, chat_page, driver_browser, menu_icon, message):
        chat_page.chatplus_plus_menu_click(menu_icon)
        chat_page.chatplus_send_message(message)

    # 취소 버튼 클릭
    def click_cancel_btn(self, driver_browser, btn_text="취소", wait_time=10):
        wait = WebDriverWait(driver_browser, wait_time)
        cancel_btn = wait.until(
            EC.element_to_be_clickable((By.XPATH, f"//button[text()='{btn_text}']"))
        )
        driver_browser.execute_script("arguments[0].scrollIntoView({block: 'center'});", cancel_btn)
        cancel_btn.click()
        wait.until(EC.invisibility_of_element_located((By.XPATH, f"//button[text()='{btn_text}']")))

    #생성 버튼 클릭
    def click_start_btn(self, driver_browser, btn_text_xpath, wait_time=10):
        wait = WebDriverWait(driver_browser, wait_time)
        start_btn = wait.until(
            EC.element_to_be_clickable((By.XPATH, btn_text_xpath))
        )
        driver_browser.execute_script("arguments[0].scrollIntoView({block: 'center'});", start_btn)
        start_btn.click()
        wait.until(EC.invisibility_of_element_located((By.XPATH, btn_text_xpath)))

    def test_chatplus_ppt(self, chat_page, driver_browser):
        self.send_chatplus_message(chat_page, driver_browser, "presentation-screenIcon", "대한민국 독도 소개 PPT 만들어줘")

        user_msg = WebDriverWait(driver_browser, 30).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "[data-step-type='user_message']"))
        )
        assert user_msg.is_displayed(), "❌ 메시지 전송 실패"

    def test_chatplus_ppt_cancel(self, driver_browser):
        self.click_cancel_btn(driver_browser)

        canceled_buttons = driver_browser.find_elements(By.XPATH, "//button[text()='취소']")
        assert len(canceled_buttons) == 0, "❌ 취소 버튼 클릭 실패"

    def test_chatplus_ppt_start(self, chat_page, driver_browser):
        self.test_chatplus_ppt(chat_page, driver_browser)
        self.click_start_btn(driver_browser, "//button[contains(text(),'생성')]")

        buttons = driver_browser.find_elements(By.XPATH, "//button[contains(text(),'생성')]")
        assert len(buttons) == 0, "❌ PPT 생성 버튼 유지됨"