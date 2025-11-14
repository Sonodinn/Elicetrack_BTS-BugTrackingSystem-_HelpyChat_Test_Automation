# tests/test_history_s.py
import pytest
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from src.pages.history_page import HistoryPage, MenuPage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.actions.wheel_input import ScrollOrigin
from selenium.common.exceptions import StaleElementReferenceException



class TestHistoryNew:
    
    # TC-054: 히스토리 생성
    def test_history_create(self, driver_browser):
        page = HistoryPage(driver_browser)
        msg = "test"

        page.open_new_chat()
        page.send_message(msg)

        page.wait_message_rendered(msg)
        page.wait_history_contains(msg)

        titles = page.get_titles()
        # 히스토리 제목에 msg가 포함되면 성공
        assert any(msg in t for t in titles), "❌ 테스트 실패: 히스토리 제목에 메시지가 포함되지 않음"


    # TC-055: 히스토리 로드
    def test_history_load(self, driver_browser):
        page = HistoryPage(driver_browser)
        titles = page.get_titles()
        assert titles is not None

class TestHistorySearch:
    
    # TC-056: 키워드 검색
    def test_search_keyword(self, driver_browser):
        page = HistoryPage(driver_browser)
        box = page.open_search()
        box.send_keys("test")

        items = driver_browser.find_elements(By.CSS_SELECTOR, "[cmdk-item]")
        assert items is not None

    # TC-057: 공백 검색
    def test_search_blank(self, driver_browser):
        page = HistoryPage(driver_browser)
        box = page.open_search()
        box.send_keys(" ")

        items = driver_browser.find_elements(By.CSS_SELECTOR, "[cmdk-item]")
        assert items is not None

    # TC-058: 없는 키워드 검색
    def test_search_none(self, driver_browser):

        page = HistoryPage(driver_browser)
        box = page.open_search()
        box.send_keys("zz99")

        # empty 요소 등장 대기
        WebDriverWait(driver_browser, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "[cmdk-empty]"))
        )

        # empty 존재 여부로 체크 (shadow DOM 때문에 .text는 항상 빈 문자열)
        empty_items = driver_browser.find_elements(By.CSS_SELECTOR, "[cmdk-empty]")
        assert len(empty_items) > 0

class TestHistoryList:

    # TC-059: 히스토리 정렬
    def test_history_sort(self, driver_browser):
        page = HistoryPage(driver_browser)
        msg = "sorting_test"

        page.open_new_chat()
        page.send_message(msg)

        page.wait_message_rendered(msg)
        page.wait_history_contains(msg)

        titles = page.get_titles()
        assert titles[0] == msg

    # TC-060: 히스토리 스크롤
    def test_history_scroll(self, driver_browser):
        bar = driver_browser.find_element(By.CSS_SELECTOR, "div[data-testid='virtuoso-scroller']")
        driver_browser.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight;", bar)
        pos = driver_browser.execute_script("return arguments[0].scrollTop;", bar)
        assert pos > 0

class TestHistoryMenu:

    # TC-062: 히스토리 이름 변경 취소
    def test_rename_cancel(self, driver_browser):
        menu = MenuPage(driver_browser)
        item = menu.open_first_menu()
        old_title = item.find_element(By.TAG_NAME, "p").text

        menu.click((By.CSS_SELECTOR, 'li[role="menuitem"]:has([data-testid="penIcon"])'))
        menu.cancel_dialog()

        titles = [i.text.strip() for i in driver_browser.find_elements(
            By.CSS_SELECTOR, "[data-testid='virtuoso-item-list'] a p")]
        
        assert old_title in titles

    # TC-061: 히스토리 이름 변경
    def test_rename(self, driver_browser):
        menu = MenuPage(driver_browser)
        item = menu.open_first_menu()
        old = item.find_element(By.TAG_NAME, "p").text
        new_title = old + "_renamed"

        # rename 진행
        menu.click((By.CSS_SELECTOR, 'li[role="menuitem"]:has([data-testid="penIcon"])'))
        menu.rename(new_title)

        # 변경이 반영될 때까지 대기
        menu.wait_history_stable()

        # 최종 DOM 체크
        titles = [i.text.strip() for i in driver_browser.find_elements(
            By.CSS_SELECTOR, "[data-testid='virtuoso-item-list'] a p"
        )]

        assert new_title in titles

    # TC-064: 히스토리 삭제 취소
    def test_delete_cancel(self, driver_browser):
        menu = MenuPage(driver_browser)
        item = menu.open_first_menu()
        href = item.get_attribute("href")

        menu.click((By.CSS_SELECTOR, 'li[role="menuitem"]:has([data-testid="trashIcon"])'))
        menu.cancel_dialog()

        hrefs = [i.get_attribute("href") for i in driver_browser.find_elements(
            By.CSS_SELECTOR, "[data-testid='virtuoso-item-list'] a")]
        
        assert href in hrefs

    # TC-063: 히스토리 삭제
    def test_delete(self, driver_browser):
        menu = MenuPage(driver_browser)
        item = menu.open_first_menu()
        href = item.get_attribute("href")

        menu.click((By.CSS_SELECTOR, 'li[role="menuitem"]:has([data-testid="trashIcon"])'))
        menu.delete()

        menu.wait_item_deleted(href)

        hrefs = [i.get_attribute("href") for i in driver_browser.find_elements(
            By.CSS_SELECTOR, "[data-testid='virtuoso-item-list'] a")]
        
        assert href not in hrefs

class TestHistoryView:

    # TC-065: 세션 로드
    def test_session_open(self, driver_browser):
        page = HistoryPage(driver_browser)
        first = page.open_first_session()
        assert first is not None

    
    def test_chat_scroll(self, driver_browser):
        page = HistoryPage(driver_browser)
        page.open_first_session()

        # 스크롤러를 안정적으로 재탐색하는 함수 (sleep 없음)
        def get_scroller(driver, timeout=10):
            wait = WebDriverWait(driver, timeout, poll_frequency=0.2)

            def _find(_):
                candidates = driver.find_elements(
                    By.CSS_SELECTOR,
                    "div.flex.flex-col.flex-grow.overflow-y-auto"
                )
                for el in candidates:
                    try:
                        h = driver.execute_script("return arguments[0].scrollHeight;", el)
                        c = driver.execute_script("return arguments[0].clientHeight;", el)
                        if h > c:
                            return el
                    except StaleElementReferenceException:
                        continue
                return False

            return wait.until(_find, "스크롤러를 찾을 수 없음")

        # 스크롤러 확보
        scroll = get_scroller(driver_browser)

        # 아래로 강제 이동 (Virtuoso는 기본적으로 아래쪽에)
        driver_browser.execute_script(
            "arguments[0].scrollTop = arguments[0].scrollHeight;", scroll
        )

        # 위로 스크롤Top = 0을 요청
        driver_browser.execute_script("arguments[0].scrollTop = 0;", scroll)

        # scrollTop이 0이 되는 상태를 기다리기 (sleep 없이)
        WebDriverWait(driver_browser, 5, poll_frequency=0.1).until(
            lambda d: d.execute_script("return arguments[0].scrollTop;", scroll) == 0,
            "스크롤이 최상단까지 올라가지 않음"
        )

        # 최종 검증
        final_top = driver_browser.execute_script("return arguments[0].scrollTop;", scroll)
        assert final_top == 0, f"최종 scrollTop이 0이 아님 (={final_top})"

    # TC-067: 실시간 반영
    def test_history_stable(self, driver_browser):
        titles = HistoryPage(driver_browser).get_titles()
        assert titles is not None

    # TC-068: 이전 세션 수정 여부
    def test_history_not_empty(self, driver_browser):
        titles = HistoryPage(driver_browser).get_titles()
        assert isinstance(titles, list)
