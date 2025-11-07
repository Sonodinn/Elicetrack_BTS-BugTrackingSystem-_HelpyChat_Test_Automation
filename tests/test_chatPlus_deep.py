import pytest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from src.pages.login_page import LoginPage
# 테스트페이지: https://qaproject.elice.io/ai-helpy-chat

class TestPlusDeep:
    def test_chatplus_deep(self, driver):
        plusButton = driver.find_element(By.XPATH, '//*[@id="message-composer"]/div[2]/div/button[1]')
        plusButton.click()

        # 심층조사
        deepdiveBtn = driver.find_element(By.XPATH, "/html/body/div[3]/div[3]/ul/div[3]")
        deepdiveBtn.click()
        time.sleep(1)

        chatInput = driver.find_element(By.CSS_SELECTOR, 'textarea[placeholder="메시지를 입력하세요..." ]')
        chatInput.send_keys("후쿠오카와 사가 여행 5박 6일 일정 짜줘 한글로")
        time.sleep(1)

        chatSend = driver.find_element(By.ID, "chat-submit")
        chatSend.click()
        time.sleep(20) # 답변 제공될떄까지 유지되도록

        cancelBtn = driver.find_elemnet(By.XPATH, "//button[contains(text()), '취소')]")
        cancelBtn.click()

        time.sleep(3)