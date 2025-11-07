import pytest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from src.pages.login_page import LoginPage
# 테스트페이지: https://qatrack.elice.io/ai-helpy-chat

class TestPlus:
    def test_submit(self, browser):
        login_page = LoginPage(browser)
        login_page.login()
        plusButton = browser.find_element(By.XPATH, '//*[@id="message-composer"]/div[2]/div/button[1]')
        plusButton.click()

        time.sleep(5) 

        newImageBtn = browser.find_element(By.XPATH, "/html/body/div[3]/div[3]/ul/div[2]")
        newImageBtn.click()
        chatInput = browser.find_element(By.CSS_SELECTOR, '//*[@id="message-composer"]/div[2]/div[1]/textarea[1]')
        chatInput.send_keys("하코다테 여행 추천 코스 알려주고 5박 6일 일정 짜줘")
        chatSend = browser.find_element(By.ID, "chat-submit")
        chatSend.click()