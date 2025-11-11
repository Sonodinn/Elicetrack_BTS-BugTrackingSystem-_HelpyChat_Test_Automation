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

class TestPlusFileUpload:
    def test_chatplus_upload(self, driver_browser):
        # 파일 경로 준비
        file_name = 'test_upload_file.txt'
        up_file = '../src/resource/test_upload_file.txt'
        file_path = os.path.abspath(os.path.join(os.path.dirname(__file__), up_file))
        print(file_path)

        assert os.path.exists(file_path), f"파일이 존재하지 않습니다: {file_path}"

        wait = WebDriverWait(driver_browser, 15)

        # 1) plus 버튼 클릭

        # 2) input[type=file] 찾기 (attachments 내부 또는 전역에서 찾음)
        # 먼저 attachments 내부의 input을 시도하고, 없으면 전체 문서에서 input[type='file'] 탐색
        try:
            file_input = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "#attachments input[type='file']")))
        except Exception:
            file_input = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='file']")))

        # 3) 숨겨져 있으면 노출 (일부 환경에서 숨김 상태이면 send_keys 실패)
        try:
            if not file_input.is_displayed():
                driver_browser.execute_script(
                    "arguments[0].style.display='block'; arguments[0].style.visibility='visible'; arguments[0].style.opacity=1;",
                    file_input
                )
        except Exception:
            pass

        # 4) 파일 경로 전송 (이 동작이 시스템 파일 다이얼로그에서 파일 선택 후 '열기'를 누르는 것과 동일한 결과)
        file_input.send_keys(file_path)

        # 5) attachments 영역에 업로드된 항목(파일명)이 나타날 때까지 대기
        # 사용자가 준 업로드 후 DOM 예시를 보면 attachments > div.relative 하위에 span.truncate 에 파일명이 있음
        uploaded_item_selector = "#attachments .relative span.truncate"
        uploaded_span = WebDriverWait(driver_browser, 10).until(
            EC.text_to_be_present_in_element((By.CSS_SELECTOR, uploaded_item_selector), file_name)
        )

        # 확인용: 실제 텍스트을 읽고 검증
        uploaded_el = driver_browser.find_element(By.CSS_SELECTOR, uploaded_item_selector)
        uploaded_text = uploaded_el.text.strip()
        assert file_name in uploaded_text, f"attachments에 업로드된 파일명이 없음 (text='{uploaded_text}')"

        WebDriverWait(driver_browser, 10).until(
            EC.element_to_be_clickable((locator.CHAT_TEXTAREA))
        ).send_keys("해당 파일 확인 후 한글로 답변 줘")

        # # 6) 전송 버튼(chat-submit)이 활성화될 때까지 대기 후 클릭
        # # 제공된 DOM에서는 전송 버튼에 id="chat-submit" 이며 disabled 속성이 있음
        # chat_submit = driver_browser.find_element(By.ID, "chat-submit")

        # # 대기: disabled 속성이 사라지거나 'Mui-disabled' 클래스가 제거되는 시점까지
        # def submit_enabled(driver):
        #     el = driver.find_element(By.ID, "chat-submit")
        #     # disabled 속성 또는 aria-disabled 또는 클래스 기반 체크 모두 고려
        #     is_disabled_attr = el.get_attribute("disabled")
        #     class_attr = el.get_attribute("class") or ""
        #     return not is_disabled_attr and "Mui-disabled" not in class_attr

        # wait.until(submit_enabled)

        # # 클릭
        # wait.until(EC.element_to_be_clickable((By.ID, "chat-submit")))
        # chat_submit.click()

        ChatPage.chatplus_submit_btn_click(self, driver_browser)

        # 7) 전송 결과 확인: 채팅 메시지 리스트에 업로드된 파일명이 보이는지 확인
        # 실제 메시리스트 셀렉터는 페이지마다 다르므로 예시로 .message-list 또는 .chat-message 내부를 확인
        # 우선 페이지에서 파일명이 포함된 어떤 요소가 나오는지 기다림
        def file_appears_in_chat(driver):
            # 화면에서 file_name 텍스트를 포함하는 요소 존재 여부
            elems = driver.find_elements(By.XPATH, f"//*[contains(text(), '{file_name}')]")
            return len(elems) > 0

        # 최대 대기 15초
        WebDriverWait(driver_browser, 15).until(file_appears_in_chat)

        # 최종 검사: 하나 이상의 요소가 실제로 존재함을 assert
        found = driver_browser.find_elements(By.XPATH, f"//*[contains(text(), '{file_name}')]")
        assert len(found) > 0, "전송 후 채팅 영역에서 업로드 파일명을 찾지 못함"



