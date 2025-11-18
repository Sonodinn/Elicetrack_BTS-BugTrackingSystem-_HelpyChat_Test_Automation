# src/pages/chat_page.py
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from src.pages.base_page import BasePage
import time


class ChatPage(BasePage):
    
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def find(self, locator):
        return self.driver.find_element(*locator)

    def finds(self, locator):
        return self.driver.find_elements(*locator)

    def safe_click(self, el):
        try:
            el.click()
        except:
            self.driver.execute_script(
                "arguments[0].dispatchEvent(new MouseEvent('click', {bubbles:true}))",
                el
            )

    # 페이지 리스트에서 첫 번째 세션 열기
    def open_first_session(self):
        self.wait.until(
            EC.presence_of_element_located(
                (By.CSS_SELECTOR, "[data-testid='virtuoso-item-list']")
            )
        )
        first = self.wait.until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, "[data-testid='virtuoso-item-list'] a")
            )
        )
        self.driver.execute_script("arguments[0].scrollIntoView(true);", first)
        first.click()

    # 메시지 버블 마지막 요소 반환
    def get_last_bubble(self):
        return self.wait.until(
            EC.presence_of_element_located(
                (By.CSS_SELECTOR, "div[role='article']:last-child")
            )
        )

    # 마지막 메시지 텍스트
    def get_last_message(self):
        last = self.get_last_bubble()
        return last.text.strip()

    def last_message_contains(self, text):
        self.wait.until(
            EC.text_to_be_present_in_element(
                (By.CSS_SELECTOR, "div[role='article']:last-child"), text
            )
        )
        return True

    # 편집 버튼 클릭하여 수정 모드 진입
    def open_edit_mode(self):
        last = self.get_last_bubble()
        ActionChains(self.driver).move_to_element(last).perform()

        edit_btn = self.wait.until(
            EC.presence_of_element_located(
                (By.CSS_SELECTOR, "button[data-testid='penIcon'], button.edit-message")
            )
        )
        self.driver.execute_script(
            "arguments[0].style.visibility='visible'; arguments[0].style.display='block';",
            edit_btn
        )
        self.safe_click(edit_btn)

        # textarea가 실제로 나타날 때까지 기다림
        self.wait.until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, "textarea#edit-chat-input"))
        )

    # 수정 모드의 textarea에 텍스트 추가
    def input_edit_text(self, text):
        box = self.wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "textarea#edit-chat-input"))
        )
        box.send_keys(text)

    # textarea 텍스트 전체 교체
    def set_edit_text(self, text):
        box = self.wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "textarea#edit-chat-input"))
        )
        box.send_keys(Keys.CONTROL, "a")
        box.send_keys(Keys.DELETE)
        box.send_keys(text)

    # 수정 취소
    def cancel_edit(self):
        cancel_btn = self.wait.until(
            EC.element_to_be_clickable(
                (
                    By.CSS_SELECTOR,
                    "button.cancel-edit, div.flex.justify-end.gap-4 > button:not(.confirm-edit)"
                )
            )
        )
        self.safe_click(cancel_btn)
        self.wait.until(
            EC.invisibility_of_element_located((By.CSS_SELECTOR, "textarea#edit-chat-input"))
        )

    # 수정 완료
    def confirm_edit(self):
        confirm_btn = self.wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "button.confirm-edit"))
        )
        self.safe_click(confirm_btn)
        self.wait.until(
            EC.invisibility_of_element_located((By.CSS_SELECTOR, "textarea#edit-chat-input"))
        )

    # 수정 모드인지 여부
    def is_edit_mode(self):
        try:
            box = self.driver.find_element(By.CSS_SELECTOR, "textarea#edit-chat-input")
            return box.is_displayed()
        except:
            return False
