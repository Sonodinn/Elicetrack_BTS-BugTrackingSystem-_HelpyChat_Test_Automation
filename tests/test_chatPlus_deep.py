import pytest
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from src.pages.chat_page import ChatPage
from src.utils import locator

# TC-088 ~ TC-091
class TestPlusDeepDive:
    def deep_dive(self, driver_browser):
        wait = WebDriverWait(driver_browser, 30)
        chat_page = ChatPage(driver_browser)
        chat_page.chatplus_plus_btn_click()

        deep_button = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "[data-testid='book-open-coverIcon']"))
        )
        deep_button.click()

        wait.until(
            EC.element_to_be_clickable(locator.CHAT_TEXTAREA)
        ).send_keys("대한민국의 커피 선호도를 조사해줘")

        chat_page.chatplus_submit_btn_click()

        deep_action_btn = wait.until(
            EC.presence_of_all_elements_located((By.XPATH, "//button[text()='취소' or text()='시작']"))
        )
        assert deep_action_btn, "❌ 심층 조사 답변 수신 실패 (취소/시작 버튼 없음)"

    def test_chatplus_deep_click(self, driver_browser):
        self.deep_dive(driver_browser)

    def test_chatplus_deep_cancel(self, driver_browser):
        wait = WebDriverWait(driver_browser, 30)
        deep_cancel = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[text()='취소']"))
        )
        driver_browser.execute_script("arguments[0].scrollIntoView({block: 'center'});", deep_cancel)
        deep_cancel.click()
        
        wait.until(EC.invisibility_of_element_located((By.XPATH, "//button[text()='취소']")))
        assert not driver_browser.find_elements(By.XPATH, "//button[text()='취소']"), "❌ 취소 버튼 클릭 실패"
    
    def test_chatplus_deep_start(self, driver_browser):
        wait = WebDriverWait(driver_browser, 30)
        self.deep_dive(driver_browser)

        deep_start_btn = wait.until(
            EC.element_to_be_clickable((By.CLASS_NAME, "bg-primary"))
        )
        # ((By.XPATH, "//button[contains(text(),'시작')]"))
        driver_browser.execute_script("arguments[0].scrollIntoView({block: 'center'});", deep_start_btn)
        deep_start_btn.click()

        wait.until(EC.invisibility_of_element_located((By.CLASS_NAME, "bg-primary")))
        assert not driver_browser.find_elements(By.CLASS_NAME, "bg-primary"), "❌ 시작 버튼 클릭 실패"
