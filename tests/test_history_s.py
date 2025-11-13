#tests/test_history_s.py
import pytest
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from src.pages.history_page import HistoryPage, MenuPage


class TestHistoryNew:
    
    # TC-054: 히스토리 생성
    def test_history_create(self, driver_browser):
        page = HistoryPage(driver_browser)
        msg = "testing"

        page.open_new_chat()
        page.send_message(msg)

        page.wait_message_rendered(msg)
        page.wait_history_contains(msg)

        titles = page.get_titles()
        assert msg in titles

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

        msg = driver_browser.find_element(By.CSS_SELECTOR, "[cmdk-list]").text
        assert ("대화 내역이 없습니다" in msg) or (msg.strip() == "")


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

        menu.click((By.CSS_SELECTOR, 'li[role="menuitem"]:has([data-testid="penIcon"])'))
        menu.rename(new_title)
        self.wait_history_contains(driver_browser, new_title)

        titles = [i.text.strip() for i in driver_browser.find_elements(
            By.CSS_SELECTOR, "[data-testid='virtuoso-item-list'] a p")]
        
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
        self.wait_item_deleted(driver_browser, href)

        hrefs = [i.get_attribute("href") for i in driver_browser.find_elements(
            By.CSS_SELECTOR, "[data-testid='virtuoso-item-list'] a")]
        
        assert href not in hrefs


class TestHistoryView:

    # TC-065: 세션 로드
    def test_session_open(self, driver_browser):
        page = HistoryPage(driver_browser)
        first = page.open_first_session()
        assert first is not None

    # TC-066: 본문 스크롤
    def test_chat_scroll(self, driver_browser):
        page = HistoryPage(driver_browser)
        page.open_first_session()

        scroll = driver_browser.find_element(By.CSS_SELECTOR, "div[data-testid='chat-scroller']")
        driver_browser.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight;", scroll)

        pos = driver_browser.execute_script("return arguments[0].scrollTop;", scroll)
        assert pos > 0

    # TC-067: 실시간 반영
    def test_history_stable(self, driver_browser):
        titles = HistoryPage(driver_browser).get_titles()
        assert titles is not None

    # TC-068: 이전 세션 수정 여부
    def test_history_not_empty(self, driver_browser):
        titles = HistoryPage(driver_browser).get_titles()
        assert isinstance(titles, list)
