import pytest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from src.pages.login_page import LoginPage
# 테스트페이지: https://qaproject.elice.io/ai-helpy-chat

class TestPlusImage:
    def test_chatplus_click_image(self, driver):

    # 명시적 대기 추가!!!!
    # wait = WebDriverWait(driver, 10)        
        plusButton = driver.find_element(By.XPATH, '//*[@id="message-composer"]/div[2]/div/button[1]')
        plusButton.click()

        newImageBtn = driver.find_element(By.XPATH, "/html/body/div[3]/div[3]/ul/div[2]")
        newImageBtn.click()

        chatInput = driver.find_element(By.CSS_SELECTOR, 'textarea[placeholder="메시지를 입력하세요..." ]')
        chatInput.send_keys("아기 사자 그려줘")
        chatSend = driver.find_element(By.ID, "chat-submit")
        chatSend.click()

        time.sleep(10)

        ''' 답변 수신 후 해당 이미지 클릭? '''

# plus_menu = driver.find_elements(By.XPATH, "/html/body/div[3]/div[3]/ul")

# print(type(plus_menu))
# for i in range(len(plus_menu)):
    # print(f"인덱스:{i}")
# plusMenu = ""
# for plusMenu in plus_menu:
#     print(type(plusMenu))
#     print(plusMenu.text)

# target_text = "이미지 생성"

# for element in plus_menu:
#     if element.text == target_text:
#         element.click()
#         break