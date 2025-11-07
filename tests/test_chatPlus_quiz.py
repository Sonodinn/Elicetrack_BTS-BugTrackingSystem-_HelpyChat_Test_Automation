import pytest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from src.pages.login_page import LoginPage
# 테스트페이지: https://qaproject.elice.io/ai-helpy-chat

class TestPlusQuiz:
    def test_chatplus_quiz(self, driver):
        plusButton = driver.find_element(By.XPATH, '//*[@id="message-composer"]/div[2]/div/button[1]')
        plusButton.click()

        quizBtn = driver.find_element(By.XPATH, "/html/body/div[3]/div[3]/ul/div[5]")
        quizBtn.click()
        time.sleep(1)

        chatInput = driver.find_element(By.CSS_SELECTOR, 'textarea[placeholder="메시지를 입력하세요..." ]')
        chatInput.send_keys("유재석에 대한 퀴즈 만들어줘")
        time.sleep(3)

        chatSend = driver.find_element(By.ID, "chat-submit")
        chatSend.click()
        time.sleep(20) # 답변 제공될떄까지 유지되도록
