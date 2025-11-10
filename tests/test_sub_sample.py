import pytest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from src.pages.login_page import LoginPage
from src.pages.main_page import MainPage
# 테스트페이지: https://qaproject.elice.io/ai-helpy-chat
# 주영님과 함께하기 위해 작성한 코드...ㅠ

class TestPlus:
    def test_chat_plusclick(self, driver_browser):

    # 명시적 대기 추가!!!!
    # wait = WebDriverWait(driver, 10)        
        plusButton = driver_browser.find_element(By.XPATH, '//*[@id="message-composer"]/div[2]/div/button[1]')
        plusButton.click()

        newImageBtn = driver_browser.find_element(By.XPATH, "/html/body/div[3]/div[3]/ul/div[2]")
        newImageBtn.click()

        chatInput = driver_browser.find_element(By.XPATH, '//*[@id="message-composer"]/div[2]/div[1]/textarea[1]')
        chatInput.send_keys("명언20개 알려줘")
        chatSend = driver_browser.find_element(By.ID, "chat-submit")
        chatSend.click()

        time.sleep(10)

        scroll_chat = driver_browser.find_element(By.XPATH, '//*[@id=":rm:"]/div/div/div[2]/div/div/div[2]/div[1]')
        
        driver_browser.execute_script("arguments[0].scrollTop = 0", scroll_chat)
        time.sleep(10)

        # goodBtn = driver.find_element(By.XPATH, '//*[@id=":rm:"]/div/div/div[2]/div/div/div[2]/div[2]/button')
        # goodBtn.click()
        # time.sleep(10)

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