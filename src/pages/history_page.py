# pages/history_page.py
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from .base_page import BasePage
from src.utils import locator


class HistoryPage(BasePage):

    # 메시지 렌더 대기
    def wait_message_rendered(self, msg):
        def _check(_):
            bubbles = self.driver.find_elements(By.CSS_SELECTOR, "div[role='article']")
            if not bubbles:
                return False
            return msg in bubbles[-1].text.strip()
        WebDriverWait(self.driver, 15).until(_check)

    # 히스토리 반영 대기
    def wait_history_contains(self, msg):
        def _check(_):
            titles = self.get_titles()
            return any(msg in t for t in titles)
        WebDriverWait(self.driver, 15).until(_check)

    # 새 대화 열기
    def open_new_chat(self):
        self.click(locator.NEWCHAT_BTN)
        return self.find(locator.CHAT_TEXTAREA)

    # 메시지 전송
    def send_message(self, msg):
        textarea = self.find(locator.CHAT_TEXTAREA)
        ActionChains(self.driver).click(textarea)\
                                 .send_keys(msg)\
                                 .send_keys(Keys.ENTER)\
                                 .perform()

    # 히스토리 제목 리스트
    def get_titles(self):
        def _extract():
            items = self.finds(locator.HISTORY_ITEM_TITLE)
            return [i.text.strip() for i in items if i.text.strip()]
        return self.retry(_extract)

    # 첫 번째 세션 열기
    def open_first_session(self):
        first = self.find(locator.HISTORY_ITEM)
        self.driver.execute_script("arguments[0].click();", first)
        return first

    # 검색창 열기
    def open_search(self):
        self.click(locator.SEARCH_BTN)
        box = self.find(locator.SEARCH_INPUT)
        box.send_keys(Keys.CONTROL, "a")
        box.send_keys(Keys.BACKSPACE)
        return box


class MenuPage(BasePage):

    # 첫 번째 아이템의 메뉴 열기
    def open_first_menu(self):
        item = self.find(locator.HISTORY_ITEM)

        # Virtuoso hover 보정
        self.driver.execute_script("""
            const btn = arguments[0].querySelector('[data-testid="moreIcon"], button');
            if (btn) {
                btn.style.opacity='1';
                btn.style.visibility='visible';
                btn.style.pointerEvents='auto';
            }
        """, item)

        menu_btn = item.find_element(By.CSS_SELECTOR, "[class*='menu-button'] button")
        self.driver.execute_script("arguments[0].click();", menu_btn)
        return item

    # 이름 변경
    def rename(self, new_name):
        input_box = self.find((By.CSS_SELECTOR, "input[type='text']"))

        input_box.send_keys(Keys.CONTROL, "a")
        input_box.send_keys(Keys.BACKSPACE)
        input_box.send_keys(new_name)

        ok_btn = self.find(
            (By.CSS_SELECTOR, ".MuiDialogActions-root button.MuiButton-containedPrimary")
        )
        ok_btn.click()

    # 이름 변경 취소
    def cancel_dialog(self):
        cancel_btn = self.find(
            (By.CSS_SELECTOR, ".MuiDialogActions-root button.MuiButton-containedInherit")
        )
        cancel_btn.click()

    # 삭제
    def delete(self):
        delete_btn = self.find(
            (By.CSS_SELECTOR, ".MuiDialogActions-root button.MuiButton-containedError")
        )
        delete_btn.click()

    def wait_history_rerender(self):
        WebDriverWait(self.driver, 15).until(
            lambda d: len(
                d.find_elements(By.CSS_SELECTOR, "[data-testid='virtuoso-item-list'] a")
            ) > 0
        )

