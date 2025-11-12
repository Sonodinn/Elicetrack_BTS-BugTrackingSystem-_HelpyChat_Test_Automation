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