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

class TestPlusDeep:
    def chatplus_deep(self, driver_browser):
        ChatPage.chatplus_plus_btn_click(self, driver_browser)

        # 심층조사
        deepdiveBtn = driver_browser.find_element(By.CSS_SELECTOR, "[data-testid='book-open-coverIcon']")
        deepdiveBtn.click()
        time.sleep(1)
        ''' '''

        WebDriverWait(driver_browser, 10).until(
            EC.element_to_be_clickable((locator.CHAT_TEXTAREA))
        ).send_keys("대한민국의 커피 선호도를 조사해줘")

        ChatPage.chatplus_submit_btn_click(self, driver_browser)
        time.sleep(20) # 답변 제공될떄까지 유지되도록
        ''' '''

    # 심층조사 취소
    def test_chatplus_deep_cancel(self, driver_browser):
        self.chatplus_deep()
        WebDriverWait(driver_browser, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//button[text()='취소']"))
        ).click()
        

    # 심층조사 시작
    def test_chatplus_deep_start(self, driver_browser):
        self.chatplus_deep()
        WebDriverWait(driver_browser, 10).until(
            EC.element_to_be_clickable((By.CLASS_NAME, "bg-primary"))
        ).click()

        time.sleep(5)