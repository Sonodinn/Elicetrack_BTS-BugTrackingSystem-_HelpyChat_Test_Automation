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