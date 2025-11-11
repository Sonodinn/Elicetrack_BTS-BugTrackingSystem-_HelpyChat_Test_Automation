import pytest
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from src.pages.chat_page import ChatPage
from src.utils import locator


class TestPlusDeep:
    def deep_click(self, driver_browser):
        chat_page = ChatPage(driver_browser)
        chat_page.chatplus_plus_btn_click()

        deep_button = WebDriverWait(driver_browser, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "[data-testid='book-open-coverIcon']"))
        )
        deep_button.click()

        WebDriverWait(driver_browser, 10).until(
            EC.element_to_be_clickable(locator.CHAT_TEXTAREA)
        ).send_keys("대한민국의 커피 선호도를 조사해줘")

        chat_page.chatplus_submit_btn_click()

    def test_chatplus_deep_click(self, driver_browser):
        self.deep_click(driver_browser)

    def test_chatplus_deep_cancel(self, driver_browser):
        deep_cancel = WebDriverWait(driver_browser, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//button[text()='취소']"))
        )
        driver_browser.execute_script("arguments[0].scrollIntoView({block: 'center'});", deep_cancel)
        deep_cancel.click()
        time.sleep(2)
        assert not driver_browser.find_elements(By.XPATH, "//button[text()='취소']"), "❌ 취소 버튼 클릭 실패"
    
    def test_chatplus_deep_start(self, driver_browser):
        self.deep_click(driver_browser)
        deep_start_btn = WebDriverWait(driver_browser, 10).until(
            EC.element_to_be_clickable((By.CLASS_NAME, "bg-primary"))
        )

        driver_browser.execute_script("arguments[0].scrollIntoView({block: 'center'});", deep_start_btn)
        deep_start_btn.click()
