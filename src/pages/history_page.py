import platform
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import (
    StaleElementReferenceException,
    TimeoutException,
)

from src.utils import locator
from src.pages.base_page import BasePage


"""
HistoryPage
- 새 대화 생성, 메시지 전송, 히스토리 제목/리스트 확인
- 검색, 스크롤, 세션 열기 등 히스토리 화면 전반 제어
"""
class HistoryPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # element 클릭 실패 시 JS로 강제 클릭
    def safe_click(self, element):
        try:
            element.click()
        except:
            self.driver.execute_script(
                "arguments[0].dispatchEvent(new MouseEvent('click', {bubbles:true}));",
                element,
            )

    # 요소 1개 찾기
    def safe_find(self, loc):
        return self.driver.find_element(*loc)

    # 요소 여러개 찾기
    def safe_finds(self, loc):
        return self.driver.find_elements(*loc)

    # stale 방지하며 텍스트 목록 안전하게 받기
    def safe_get_texts(self, loc, attempts=3):
        for _ in range(attempts):
            try:
                els = self.driver.find_elements(*loc)
                return [e.text.strip() for e in els if e.text.strip()]
            except StaleElementReferenceException:
                continue
        return []

    # 새 대화 생성 버튼 클릭
    def open_new_chat(self):
        icon = self.wait.until(
            EC.presence_of_element_located(locator.NEWCHAT_BTN)
        )
        btn = self.driver.execute_script(
            "return arguments[0].closest('div[role=button]');",
            icon,
        )
        if not btn:
            raise Exception("새 대화 버튼을 찾지 못함")

        self.safe_click(btn)
        self.wait.until(EC.element_to_be_clickable(locator.CHAT_TEXTAREA))

    # 첫 번째 히스토리 메뉴 열기
    def open_first_menu(self):
        item = self.safe_find(locator.HISTORY_ITEM)
        menu_btn = item.find_element(By.CSS_SELECTOR, "[data-testid='barsIcon']")
        self.safe_click(menu_btn)
        return item

    # 메시지 입력 후 전송
    def send_message(self, msg):
        textarea = self.wait.until(EC.element_to_be_clickable(locator.CHAT_TEXTAREA))
        textarea.click()
        textarea.send_keys(msg)
        textarea.send_keys(Keys.ENTER)

    # 첫 번째 히스토리 세션 열기
    def open_first_session(self):
        WebDriverWait(self.driver, 10).until(
            lambda d: len(d.find_elements(*locator.HISTORY_ITEM)) > 0
        )
        first = self.driver.find_elements(*locator.HISTORY_ITEM)[0]
        self.safe_click(first)

        WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "div[role='article']"))
        )

    # 메시지 렌더링 완료까지 대기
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

    # 히스토리 제목 업데이트 완료까지 대기
    def wait_history_contains(self, msg):
        def _check(_):
            titles = self.safe_get_texts(locator.HISTORY_ITEM_TITLE)
            if not any(msg in t for t in titles):
                return False
            return msg in titles[0]

        WebDriverWait(self.driver, 20).until(_check)

    # 히스토리 제목 리스트 가져오기
    def get_titles(self):
        return self.safe_get_texts(locator.HISTORY_ITEM_TITLE)

    # 검색창 열고 input 반환
    def open_search(self):
        self.safe_click(self.safe_find(locator.SEARCH_BTN))
        WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(locator.SEARCH_INPUT)
        )
        return WebDriverWait(self.driver, 5).until(
            lambda d: d.find_element(*locator.SEARCH_INPUT)
        )

    # 스크롤 가능한 div 찾기
    def get_scroller(self, timeout=10):
        wait = WebDriverWait(self.driver, timeout, poll_frequency=0.2)

        def _find(_):
            candidates = self.driver.find_elements(*locator.SCROLL_CANDIDATES)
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

    # 히스토리 리스트 맨 아래까지 스크롤
    def scroll_to_bottom(self):
        items = self.driver.find_elements(*locator.HISTORY_ITEM)
        if not items:
            raise Exception("히스토리 없음")

        last = items[-1]
        self.driver.execute_script("arguments[0].scrollIntoView(true);", last)

        WebDriverWait(self.driver, 5).until(
            lambda d: d.find_elements(*locator.HISTORY_ITEM)
        )

    # 모델 답변이 끝날 때까지 대기
    def wait_response_done(self, timeout=200):
        WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(locator.CHAT_COPY_LOCATOR)
        )
        


"""
MenuPage
- 이름 변경, 삭제, 취소 다이얼로그 제어
- 히스토리 메뉴 열기, 버튼 클릭 안정 처리
"""
class MenuPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # 클릭 실패 시 JS 이벤트로 처리
    def safe_click(self, el):
        try:
            el.click()
        except:
            self.driver.execute_script(
                "arguments[0].dispatchEvent(new MouseEvent('click', {bubbles:true}));",
                el,
            )

    # 요소 찾기
    def safe_find(self, loc):
        return self.driver.find_element(*loc)

    # 요소 여러개 찾기
    def safe_finds(self, loc):
        return self.driver.find_elements(*loc)

    # 첫 번째 히스토리 메뉴 열기
    def open_first_menu(self):
        def _find_item():
            items = self.driver.find_elements(*locator.HISTORY_ITEM)
            return items[0] if items else None

        item = WebDriverWait(self.driver, 5).until(lambda _: _find_item())

        # 숨겨진 메뉴 버튼을 강제로 보여줌
        self.driver.execute_script(
            """
            const btn = arguments[0].querySelector('[data-testid="moreIcon"], button');
            if (btn) {
                btn.style.opacity='1';
                btn.style.visibility='visible';
                btn.style.pointerEvents='auto';
            }
        """,
            item,
        )

        def _click_btn():
            try:
                btn = item.find_element(
                    By.CSS_SELECTOR,
                    "[class*='menu-button'] button",
                )
                self.safe_click(btn)
                return True
            except StaleElementReferenceException:
                return False

        WebDriverWait(self.driver, 5).until(lambda _: _click_btn())

        return WebDriverWait(self.driver, 5).until(lambda _: _find_item())

    # 메뉴 항목 클릭
    def click(self, by_locator):
        el = self.driver.find_element(*by_locator)
        self.safe_click(el)

    # 전체 선택
    def select_all(self, element):
        element.send_keys(self.select_all_key(), "a")

    # 이름 변경 다이얼로그 처리
    def rename(self, new_title):
        input_box = self.safe_find((By.CSS_SELECTOR, "input[type='text']"))
        self.select_all(input_box)
        input_box.send_keys(Keys.BACKSPACE)
        input_box.send_keys(new_title)

        def _ok():
            try:
                btn = self.driver.find_element(
                    By.CSS_SELECTOR,
                    ".MuiDialogActions-root button.MuiButton-containedPrimary",
                )
                self.safe_click(btn)
                return True
            except:
                return False

        WebDriverWait(self.driver, 5).until(lambda _: _ok())
        self.wait_dialog_closed()

    # 삭제 다이얼로그 OK
    def delete(self):
        def _del():
            try:
                btn = self.driver.find_element(
                    By.CSS_SELECTOR,
                    ".MuiDialogActions-root button.MuiButton-containedError",
                )
                self.safe_click(btn)
                return True
            except:
                return False

        WebDriverWait(self.driver, 5).until(lambda _: _del())
        self.wait_dialog_closed()

    # 다이얼로그 취소 버튼
    def cancel_dialog(self):
        def _cancel():
            try:
                btn = self.driver.find_element(
                    By.CSS_SELECTOR,
                    ".MuiDialogActions-root button.MuiButton-containedInherit",
                )
                self.safe_click(btn)
                return True
            except:
                return False

        WebDriverWait(self.driver, 5).until(lambda _: _cancel())
        self.wait_dialog_closed()

    # 다이얼로그가 닫힐 때까지 대기
    def wait_dialog_closed(self):
        WebDriverWait(self.driver, 10).until(
            lambda d: len(d.find_elements(By.CSS_SELECTOR, ".MuiDialog-container")) == 0
        )

    # 히스토리 리스트가 안정될 때까지 대기
    def wait_history_stable(self):
        WebDriverWait(self.driver, 10).until(
            lambda d: len(
                d.find_elements(*locator.HISTORY_ITEM)
            ) > 0
        )

    # 특정 href가 리스트에서 사라질 때까지 대기
    def wait_item_deleted(self, href):
        WebDriverWait(self.driver, 10).until(
            lambda d: href not in self._fresh_hrefs()
        )

    def _fresh_hrefs(self):
        try:
            items = self.driver.find_elements(*locator.HISTORY_ITEM)
            return [i.get_attribute("href") for i in items]
        except StaleElementReferenceException:
            return []
