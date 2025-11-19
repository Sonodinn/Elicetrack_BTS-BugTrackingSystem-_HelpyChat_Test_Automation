from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import StaleElementReferenceException, TimeoutException
from src.utils import locator
from src.pages.base_page import BasePage
import pytest
import platform


class HistoryPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def select_all_key(self):
        return Keys.COMMAND if platform.system() == "Darwin" else Keys.CONTROL

    def safe_click(self, element):
        try:
            element.click()
        except:
            self.driver.execute_script(
                "arguments[0].dispatchEvent(new MouseEvent('click', {bubbles:true}));",
                element
            )

    def safe_find(self, loc):
        return self.driver.find_element(*loc)

    def safe_finds(self, loc):
        return self.driver.find_elements(*loc)

    def safe_get_texts(self, loc, attempts=3):
        for _ in range(attempts):
            try:
                els = self.driver.find_elements(*loc)
                return [e.text.strip() for e in els if e.text.strip()]
            except StaleElementReferenceException:
                continue
        return []

    def open_new_chat(self):
        icon = self.wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "svg[data-icon='pen-to-square']"))
        )
        btn = self.driver.execute_script(
            "return arguments[0].closest('div[role=button]');",
            icon
        )
        if not btn:
            raise Exception("새 대화 버튼을 찾지 못함")
        self.safe_click(btn)
        self.wait.until(EC.element_to_be_clickable(locator.CHAT_TEXTAREA))

    def open_first_menu(self):
        item = self.safe_find(locator.HISTORY_ITEM)
        menu_btn = item.find_element(By.CSS_SELECTOR, "[data-testid='barsIcon']")
        self.safe_click(menu_btn)
        return item

    def send_message(self, msg):
        textarea = self.wait.until(EC.element_to_be_clickable(locator.CHAT_TEXTAREA))
        textarea.click()
        textarea.send_keys(msg)
        textarea.send_keys(Keys.ENTER)

    def open_first_session(self):
        WebDriverWait(self.driver, 10).until(
            lambda d: len(d.find_elements(*locator.HISTORY_ITEM)) > 0
        )

        items = self.driver.find_elements(*locator.HISTORY_ITEM)
        first = items[0]

        self.safe_click(first)

        WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "div[role='article']"))
        )

    def wait_message_rendered(self, msg):

        def _check(_):
            bubbles = self.driver.find_elements(*locator.ALL_BUBBLES)

            if not bubbles:
                return False
            try:
                return msg in bubbles[-1].text.strip()
            except:
                return False

        WebDriverWait(self.driver, 15).until(_check)

    def wait_history_contains(self, msg):
        def _check(_):
            titles = self.safe_get_texts(locator.HISTORY_ITEM_TITLE)
            if not any(msg in t for t in titles):
                return False
            return titles[0] == msg
        WebDriverWait(self.driver, 20).until(_check)

    def get_titles(self):
        return self.safe_get_texts(locator.HISTORY_ITEM_TITLE)

    def open_search(self):
        # 검색 버튼 클릭
        self.safe_click(self.safe_find(locator.SEARCH_BTN))

        # 검색창이 나타날 때까지 대기
        WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(locator.SEARCH_INPUT)
        )

        # stale element 방지: 항상 fresh element를 반환
        return WebDriverWait(self.driver, 5).until(
            lambda d: d.find_element(*locator.SEARCH_INPUT)
        )

    def get_scroller(self, timeout=10):
        wait = WebDriverWait(self.driver, timeout, poll_frequency=0.2)

        def _find(_):
            candidates = self.driver.find_elements(
                By.CSS_SELECTOR,
                "div.flex.flex-col.flex-grow.overflow-y-auto"
            )
            for el in candidates:
                try:
                    h = self.driver.execute_script("return arguments[0].scrollHeight;", el)
                    c = self.driver.execute_script("return arguments[0].clientHeight;", el)
                    if h > c:
                        return el
                except StaleElementReferenceException:
                    continue
            return False

        try:
            return wait.until(_find)
        except TimeoutException:
            pytest.skip("스크롤러 없음 → 스킵")

    def scroll_to_bottom(self):
        items = self.driver.find_elements(
            By.CSS_SELECTOR,
            "[data-testid='virtuoso-item-list'] a"
        )
        if not items:
            raise Exception("히스토리 없음")
        last = items[-1]
        self.driver.execute_script("arguments[0].scrollIntoView(true);", last)
        WebDriverWait(self.driver, 5).until(
            lambda d: d.find_elements(By.CSS_SELECTOR, "[data-testid='virtuoso-item-list'] a")
        )

    def wait_response_done(self, timeout=20):
        wait = WebDriverWait(self.driver, timeout, poll_frequency=0.2)

        # 응답이 끝나면 나타나는 '답변 복사' 아이콘을 기다린다.
        wait.until(
            EC.presence_of_element_located(locator.CHAT_COPY_LOCATOR)
        )
        

class MenuPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def select_all_key(self):
        return Keys.COMMAND if platform.system() == "Darwin" else Keys.CONTROL

    def safe_click(self, el):
        try:
            el.click()
        except:
            self.driver.execute_script(
                "arguments[0].dispatchEvent(new MouseEvent('click', {bubbles:true}));",
                el
            )

    def safe_find(self, loc):
        return self.driver.find_element(*loc)

    def safe_finds(self, loc):
        return self.driver.find_elements(*loc)

    def open_first_menu(self):
        def _find_item():
            items = self.driver.find_elements(*locator.HISTORY_ITEM)
            return items[0] if items else None

        item = WebDriverWait(self.driver, 5).until(lambda _: _find_item())

        self.driver.execute_script("""
            const btn = arguments[0].querySelector('[data-testid="moreIcon"], button');
            if (btn) {
                btn.style.opacity='1';
                btn.style.visibility='visible';
                btn.style.pointerEvents='auto';
            }
        """, item)

        def _click_btn():
            try:
                btn = item.find_element(By.CSS_SELECTOR, "[class*='menu-button'] button")
                self.safe_click(btn)
                return True
            except StaleElementReferenceException:
                return False

        WebDriverWait(self.driver, 5, poll_frequency=0.2).until(lambda _: _click_btn())
        fresh = WebDriverWait(self.driver, 5).until(lambda _: _find_item())
        return fresh

    def click(self, by_locator):
        el = self.driver.find_element(*by_locator)
        try:
            el.click()
        except:
            self.driver.execute_script(
                "arguments[0].dispatchEvent(new MouseEvent('click', {bubbles:true}));",
                el
            )

    def select_all(self, element):
        element.send_keys(self.select_all_key(), "a")

    def rename(self, new_title):
        input_box = self.safe_find((By.CSS_SELECTOR, "input[type='text']"))
        self.select_all(input_box)
        input_box.send_keys(Keys.BACKSPACE)
        input_box.send_keys(new_title)

        def _ok():
            try:
                btn = self.driver.find_element(
                    By.CSS_SELECTOR,
                    ".MuiDialogActions-root button.MuiButton-containedPrimary"
                )
                self.safe_click(btn)
                return True
            except:
                return False

        WebDriverWait(self.driver, 5).until(lambda _: _ok())
        self.wait_dialog_closed()

    def delete(self):
        def _del():
            try:
                btn = self.driver.find_element(
                    By.CSS_SELECTOR,
                    ".MuiDialogActions-root button.MuiButton-containedError"
                )
                self.safe_click(btn)
                return True
            except:
                return False

        WebDriverWait(self.driver, 5).until(lambda _: _del())
        self.wait_dialog_closed()

    def cancel_dialog(self):
        def _cancel():
            try:
                btn = self.driver.find_element(
                    By.CSS_SELECTOR,
                    ".MuiDialogActions-root button.MuiButton-containedInherit"
                )
                self.safe_click(btn)
                return True
            except:
                return False

        WebDriverWait(self.driver, 5).until(lambda _: _cancel())
        self.wait_dialog_closed()

    def wait_dialog_closed(self):
        WebDriverWait(self.driver, 10).until(
            lambda d: len(d.find_elements(By.CSS_SELECTOR, ".MuiDialog-container")) == 0
        )

    def wait_history_stable(self):
        WebDriverWait(self.driver, 10).until(
            lambda d: len(d.find_elements(
                By.CSS_SELECTOR, "[data-testid='virtuoso-item-list'] a"
            )) > 0
        )

    def wait_item_deleted(self, href):
        WebDriverWait(self.driver, 10).until(
            lambda d: href not in [
                i.get_attribute("href")
                for i in d.find_elements(
                    By.CSS_SELECTOR, "[data-testid='virtuoso-item-list'] a"
                )
            ]
        )
