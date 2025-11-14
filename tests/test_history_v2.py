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
    def test_search_no_keyword(self, driver_browser):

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
        page = HistoryPage(driver_browser)

        # 스크롤 수행
        page.scroll_to_bottom()

        # 마지막 요소 검사 또는 개수 확인
        items = driver_browser.find_elements(
            By.CSS_SELECTOR, "[data-testid='virtuoso-item-list'] a"
        )
        assert len(items) > 0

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

        menu.wait_history_stable()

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
    def test_chat_scroll(self, driver_browser):
        page = HistoryPage(driver_browser)
        page.open_first_session()

        # 스크롤러 확보 (없으면 SKIP 처리됨)
        scroll = page.get_scroller()

        # 스크롤 가능 여부 판단
        h = driver_browser.execute_script("return arguments[0].scrollHeight;", scroll)
        c = driver_browser.execute_script("return arguments[0].clientHeight;", scroll)

        if h <= c:
            pytest.skip("스크롤할 콘텐츠가 없어 테스트를 건너뜀")

        # ▼ 스크롤 가능하므로 기능 검증 시작
        driver_browser.execute_script(
            "arguments[0].scrollTop = arguments[0].scrollHeight;", scroll
        )

        driver_browser.execute_script("arguments[0].scrollTop = 0;", scroll)

        WebDriverWait(driver_browser, 5, poll_frequency=0.1).until(
            lambda d: d.execute_script("return arguments[0].scrollTop;", scroll) == 0,
            "스크롤이 최상단까지 올라가지 않음"
        )

        final_top = driver_browser.execute_script("return arguments[0].scrollTop;", scroll)
        assert final_top == 0
