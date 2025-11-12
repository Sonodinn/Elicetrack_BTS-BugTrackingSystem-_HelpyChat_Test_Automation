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
        wait = WebDriverWait(driver_browser, 35) 
        chat_page = ChatPage(driver_browser)

        chat_page.chatplus_plus_btn_click()

        new_image_btn = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "[data-testid='imageIcon']"))
        )
        new_image_btn.click()

        wait.until(
            EC.element_to_be_clickable((locator.CHAT_TEXTAREA))
        ).send_keys("아기 사자 그려줘")
        chat_page.chatplus_submit_btn_click()

        ''' 답변 수신 후 해당 이미지 클릭 '''
        def last_image_clickable(driver):
            images = driver.find_elements(By.CSS_SELECTOR, "[class*='max-w-[300px]']")
            if images:
                return images[-1]
            return False

        last_img = wait.until(last_image_clickable)
        assert last_img.is_displayed(), "❌ 생성된 이미지 화면에 미제공"

        last_img.click()

        close_btn = wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "[aria-label*='Close']"))
        )
        assert close_btn.is_displayed(), "❌ 이미지 상세 화면 이동 안됨"

        close_btn.click()
        wait.until(EC.invisibility_of_element_located((By.CSS_SELECTOR, "[aria-label*='Close']")))
        assert not driver_browser.find_elements(By.CSS_SELECTOR, "[aria-label*='Close']"), "❌ 닫기 버튼 동작 안됨"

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