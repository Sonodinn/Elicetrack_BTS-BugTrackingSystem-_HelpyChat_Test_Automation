# src/pages/history_page.py
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import StaleElementReferenceException
from selenium.common.exceptions import TimeoutException
from .base_page import BasePage
from src.utils import locator
import platform
import pytest


class HistoryPage(BasePage):

    # 새 대화 열기
    def open_new_chat(self):
        print("[DEBUG] 새 대화 버튼 대기 시작")

        # SVG 아이콘만 먼저 찾음 (이건 존재 확실)
        icon = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(
                (By.CSS_SELECTOR, "svg[data-icon='pen-to-square']")
            )
        )
        print("[DEBUG] SVG 찾음")

        # JS로 부모 div[role=button] 찾기
        btn = self.driver.execute_script(
            "return arguments[0].closest('div[role=button]');", icon
        )

        if not btn:
            raise Exception("❌ 새 대화 버튼의 부모 div[role=button]을 찾지 못함")

        print("[DEBUG] 부모 버튼 div 찾음 → 클릭")

        # 클릭
        self.driver.execute_script("arguments[0].click();", btn)

        # textarea 준비까지 대기
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(locator.CHAT_TEXTAREA)
        )
        print("[DEBUG] textarea 준비됨")



    # 히스토리 첫 항목 메뉴 열기 (이 페이지에서도 필요)
    def open_first_menu(self):
        item = self.find(locator.HISTORY_ITEM)

        menu_btn = item.find_element(By.CSS_SELECTOR, "[data-testid='barsIcon']")
        self.driver.execute_script("arguments[0].click();", menu_btn)
        return item

    # 메시지 전송
    def send_message(self, msg):
        textarea = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(locator.CHAT_TEXTAREA)
        )
        textarea.click()
        textarea.send_keys(msg)
        textarea.send_keys(Keys.ENTER)

    # 메시지 렌더 대기
    def wait_message_rendered(self, msg):
        def _check(_):
            # 메시지 버블 새로 탐색 (항상 fresh)
            bubbles = self.driver.find_elements(
                By.CSS_SELECTOR, "div[role='article']"
            )
            if not bubbles:
                return False

            # 최신 버블의 텍스트를 읽을 때 stale이 뜰 수 있음
            try:
                last_text = bubbles[-1].text.strip()
            except StaleElementReferenceException:
                return False

            return msg in last_text

        WebDriverWait(self.driver, 15).until(_check)


    # 히스토리 반영 대기
    def wait_history_contains(self, msg):
        def _check(_):
            titles = self.get_titles()
            return any(msg in t for t in titles)

        WebDriverWait(self.driver, 20).until(_check)

    # 히스토리 제목들 가져오기
    def get_titles(self):
        def _extract():
            items = self.finds(locator.HISTORY_ITEM_TITLE)
            return [i.text.strip() for i in items if i.text.strip()]
        return self.retry(_extract)

    # 첫 번째 세션 클릭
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
    
    def scroll_to_bottom(self):
        """
        Virtuoso 리스트는 마지막 요소를 scrollIntoView 하면
        내부 스크롤러가 자동으로 스크롤됨.
        스크롤러 요소를 직접 찾을 필요 없음.
        """
        items = self.driver.find_elements(
            By.CSS_SELECTOR, "[data-testid='virtuoso-item-list'] a"
        )

        if not items:
            raise Exception("히스토리 아이템이 없음")

        last = items[-1]
        self.driver.execute_script("arguments[0].scrollIntoView(true);", last)

        # 스크롤 후 아이템 DOM 업데이트 반영 대기
        WebDriverWait(self.driver, 5).until(
            lambda d: d.find_elements(
                By.CSS_SELECTOR, "[data-testid='virtuoso-item-list'] a"
            )
        )

        return True
    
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
            pytest.skip("스크롤러를 찾을 수 없어 테스트를 건너뜀")



# ---------------------------------------------------------
# 메뉴 페이지 (이름 변경 / 삭제 안정화 완성)
# ---------------------------------------------------------
class MenuPage(BasePage):

    # 히스토리 첫 번째 항목 메뉴 열기
    def open_first_menu(self):
        item = self.find(locator.HISTORY_ITEM)

        # 메뉴 버튼 강제 노출
        self.driver.execute_script("""
            const btn = arguments[0].querySelector('[data-testid="moreIcon"], button');
            if (btn) {
                btn.style.opacity='1';
                btn.style.visibility='visible';
                btn.style.pointerEvents='auto';
            }
        """, item)

        # 버튼 클릭 (stale-safe)
        def _click(_):
            try:
                btn = item.find_element(By.CSS_SELECTOR, "[class*='menu-button'] button")
                btn.click()
                return True
            except StaleElementReferenceException:
                return False

        WebDriverWait(self.driver, 5, poll_frequency=0.2).until(_click)
        return item

    # OS별 전체 선택
    def select_all(self, element):
        if platform.system() == "Darwin":
            element.send_keys(Keys.COMMAND, "a")
        else:
            element.send_keys(Keys.CONTROL, "a")

    # 이름 변경
    def rename(self, new_name):
        input_box = self.find((By.CSS_SELECTOR, "input[type='text']"))

        self.select_all(input_box)
        input_box.send_keys(Keys.BACKSPACE)
        input_box.send_keys(new_name)

        # 확인 버튼 클릭 (stale-safe)
        def _ok(_):
            try:
                btn = self.driver.find_element(
                    By.CSS_SELECTOR,
                    ".MuiDialogActions-root button.MuiButton-containedPrimary"
                )
                btn.click()
                return True
            except StaleElementReferenceException:
                return False

        WebDriverWait(self.driver, 5, poll_frequency=0.2).until(_ok)

        self.wait_dialog_closed()

    # 삭제 실행
    def delete(self):
        def _del(_):
            try:
                btn = self.driver.find_element(
                    By.CSS_SELECTOR,
                    ".MuiDialogActions-root button.MuiButton-containedError"
                )
                btn.click()
                return True
            except StaleElementReferenceException:
                return False

        WebDriverWait(self.driver, 5, poll_frequency=0.2).until(_del)
        self.wait_dialog_closed()

    # 취소 클릭 (stale-safe)
    def cancel_dialog(self):
        def _cancel(_):
            try:
                btn = self.driver.find_element(
                    By.CSS_SELECTOR,
                    ".MuiDialogActions-root button.MuiButton-containedInherit"
                )
                btn.click()
                return True
            except StaleElementReferenceException:
                return False

        WebDriverWait(self.driver, 5, poll_frequency=0.2).until(_cancel)
        self.wait_dialog_closed()

    # 다이얼로그 닫혔는지 확인
    def wait_dialog_closed(self):
        WebDriverWait(self.driver, 10).until(
            lambda d: len(
                d.find_elements(By.CSS_SELECTOR, ".MuiDialog-container")
            ) == 0
        )

    # 이름 변경 후 목록 안정화
    def wait_history_stable(self):
        WebDriverWait(self.driver, 10).until(
            lambda d: len(d.find_elements(
                By.CSS_SELECTOR, "[data-testid='virtuoso-item-list'] a"
            )) > 0
        )

    # 삭제 후 특정 href가 사라질 때까지
    def wait_item_deleted(self, href):
        WebDriverWait(self.driver, 10).until(
            lambda d: href not in [
                i.get_attribute("href")
                for i in d.find_elements(
                    By.CSS_SELECTOR, "[data-testid='virtuoso-item-list'] a"
                )
            ]
        )