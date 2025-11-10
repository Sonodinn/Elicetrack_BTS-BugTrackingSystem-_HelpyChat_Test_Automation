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

class TestPlusGoogleSearch:
    def test_chatplus_googlesearch(self, driver_browser):
        ChatPage.chatplus_plus_btn_click(self, driver_browser)

        googleSerachBtn = driver_browser.find_element(By.XPATH, "//span[text()='구글 검색']")
        googleSerachBtn.click()

        WebDriverWait(driver_browser, 10).until(
            EC.element_to_be_clickable((locator.CHAT_TEXTAREA))
        ).send_keys("하코다테 추천 여행지 검색해줘")

        ChatPage.chatplus_submit_btn_click(self, driver_browser)
        time.sleep(20) # 답변 제공될떄까지 유지되도록

        answer = driver_browser.find_element(By.CLASS_NAME, "items-start")
        # print(answer.text)
        assert len(answer.text) != 0, '답변 수신 실패!'