import pytest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from src.pages.login_page import LoginPage
from src.pages.main_page import MainPage
from src.pages.chat_page import ChatPage
from src.utils import locator
# 테스트페이지: https://qaproject.elice.io/ai-helpy-chat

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

        # answer = driver_browser.find_element(By.CLASS_NAME, "items-start")
        answer = chat_page.wait_for_answer()
        assert len(answer) > 0, "❌ 구글 검색 응답 실패"
        # assert any(keyword in answer for keyword in ["하코다테", "여행", "추천"]), f"❌ 구글 검색 답변 잘못됨 : {answer[:100]}..."
        