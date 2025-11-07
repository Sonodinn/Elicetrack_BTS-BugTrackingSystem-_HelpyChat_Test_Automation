import time
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import StaleElementReferenceException

class TestNewChat:

    def open_new_chat(self, driver):
        for _ in range(2):
            try:
                btn = WebDriverWait(driver, 10).until(
                    EC.element_to_be_clickable((By.XPATH, "//span[text()='새 대화']/ancestor::li"))
                )
                btn.click()
                return WebDriverWait(driver, 5).until(
                    EC.presence_of_element_located((By.CSS_SELECTOR, "textarea[placeholder='Enter your message...']"))
                )
            except StaleElementReferenceException:
                time.sleep(1)
        return None

    # TC-054: 새 대화
    def test_create_new_chat_session(self, browser):
        chat_input = self.open_new_chat(browser)
        assert chat_input is not None, "새 대화 입력창이 열리지 않음"

        msg = "테스트"
        chat_input.send_keys(msg)
        time.sleep(1)

        send_btn = WebDriverWait(browser, 5).until(
            EC.element_to_be_clickable((By.ID, "chat-submit"))
        )
        send_btn.click()

        WebDriverWait(browser, 8).until(
            EC.text_to_be_present_in_element(
                (By.CSS_SELECTOR, "div.message-content div[role='article']"), msg
            )
        )

        msgs = browser.find_elements(By.CSS_SELECTOR, "div.message-content div[role='article']")
        assert any(msg in m.text for m in msgs), "전송된 메시지가 화면에 표시되지 않음"
