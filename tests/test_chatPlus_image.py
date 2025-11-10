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

class TestPlusImage:
    def test_chatplus_click_image(self, driver_browser):   
        ChatPage.chatplus_plus_btn_click(self, driver_browser)

        newImageBtn = driver_browser.find_element(By.CSS_SELECTOR, "[data-testid='imageIcon']")
        newImageBtn.click()

        WebDriverWait(driver_browser, 10).until(
            EC.element_to_be_clickable((locator.CHAT_TEXTAREA))
        ).send_keys("아기 사자 그려줘")

        ChatPage.chatplus_submit_btn_click(self, driver_browser)
        time.sleep(20)

        ''' 답변 수신 후 해당 이미지 클릭? '''
        WebDriverWait(driver_browser, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "[class*='max-w-[300px]']"))
        ).click()
        time.sleep(1)

        WebDriverWait(driver_browser, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "[aria-label*='Close']"))
        ).click()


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