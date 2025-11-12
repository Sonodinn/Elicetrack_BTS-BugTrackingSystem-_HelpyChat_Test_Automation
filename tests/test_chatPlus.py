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
        plus_btn_enabled = True

        for idx, menu_text in enumerate(menu_names):
            if not plus_btn_enabled:
                print("❌ + 버튼 비활성화 상태, 더 이상 메뉴 선택 불가")
                break

            menu_item = wait.until(
                EC.element_to_be_clickable(
                    (By.XPATH, f'//span[contains(text(),"{menu_text}")]')
                )
            )
            menu_item.click()

            chat_page.chatplus_x_btn_click()

            if idx == len(menu_names) - 1:
                plus_btn_enabled = False
            else:
                chat_page.chatplus_plus_btn_click()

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