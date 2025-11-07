import pytest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from src.pages.login_page import LoginPage
# 테스트페이지: https://qaproject.elice.io/ai-helpy-chat

class TestPlusPPT:
    def test_chatplus_ppt(self, driver):
        plusButton = driver.find_element(By.XPATH, '//*[@id="message-composer"]/div[2]/div/button[1]')
        plusButton.click()

        pptBtn = driver.find_element(By.XPATH, "/html/body/div[3]/div[3]/ul/div[6]")
        pptBtn.click()
        time.sleep(1)

        chatInput = driver.find_element(By.XPATH, '//*[@id="message-composer"]/div[2]/div[1]/textarea[1]')
        chatInput.send_keys("순창 고추장 소개 PPT 만들워줘")
        time.sleep(3)

        chatSend = driver.find_element(By.ID, "chat-submit")
        chatSend.click()
        time.sleep(20) # 답변 제공될떄까지 유지되도록