# tests/test_history.py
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
from src.pages.chat_page import ChatPage


class TestHistoryNew:
    
    # TC-054: 히스토리 생성
    def test_history_create(self, driver_browser):
        page = HistoryPage(driver_browser)
        msg = "제주도 여행 3박 4일 일정 추천"

        page.open_new_chat()
        page.send_message(msg)

        page.wait_message_rendered(msg)
        page.wait_history_contains(msg)

        titles = page.get_titles()
        assert any(msg in t for t in titles), "❌ 제목에 메시지가 포함되지 않음"


    # TC-055: 히스토리 로드
    def test_history_load(self, driver_browser):
        page = HistoryPage(driver_browser)
        titles = page.get_titles()
        assert titles is not None, "❌ 제목 목록이 None임"


class TestHistorySearch:
    
    # TC-056: 키워드 검색
    def test_search_keyword(self, driver_browser):
        page = HistoryPage(driver_browser)
        box = page.open_search()
        box.send_keys("제주도")

        WebDriverWait(driver_browser, 5).until(
            lambda d: len(d.find_elements(By.CSS_SELECTOR, "[cmdk-item]")) > 0
        )

        items = driver_browser.find_elements(By.CSS_SELECTOR, "[cmdk-item]")
        assert len(items) > 0, "❌ 해당 키워드 결과가 없음"


    # TC-057: 공백 검색
    def test_search_blank(self, driver_browser):
        page = HistoryPage(driver_browser)
        box = page.open_search()
        box.send_keys(" ")

        items = driver_browser.find_elements(By.CSS_SELECTOR, "[cmdk-item]")
        assert items is not None, "❌ 아이템 목록이 None임"

    # TC-058: 없는 키워드 검색
    def test_search_no_keyword(self, driver_browser):

        page = HistoryPage(driver_browser)
        box = page.open_search()
        box.send_keys("zz99(없는 키워드)")

        WebDriverWait(driver_browser, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "[cmdk-empty]"))
        )

        empty_items = driver_browser.find_elements(By.CSS_SELECTOR, "[cmdk-empty]")
        assert len(empty_items) > 0, "❌ 없는 키워드인데 empty 항목이 감지되지 않음"


class TestHistoryList:

    # TC-059: 히스토리 정렬
    def test_history_sort(self, driver_browser):
        page = HistoryPage(driver_browser)
        msg = "히스토리 정렬"

        page.open_new_chat()
        page.send_message(msg)

        page.wait_message_rendered(msg)
        page.wait_history_contains(msg)

        titles = page.get_titles()
        assert titles[0] == msg, "❌ 최신 히스토리가 리스트 첫 번째에 오지 않음"

    # TC-060: 히스토리 스크롤
    def test_history_scroll(self, driver_browser):
        page = HistoryPage(driver_browser)

        page.scroll_to_bottom()

        items = driver_browser.find_elements(
            By.CSS_SELECTOR, "[data-testid='virtuoso-item-list'] a"
        )
        assert len(items) > 0, "❌ 히스토리 아이템을 찾을 수 없음"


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
        
        assert old_title in titles, "❌ 원래 제목이 유지되지 않음"

    # TC-061: 히스토리 이름 변경
    def test_rename(self, driver_browser):
        menu = MenuPage(driver_browser)
        item = menu.open_first_menu()
        old = item.find_element(By.TAG_NAME, "p").text
        new_title = old + "_renamed"

        menu.click((By.CSS_SELECTOR, 'li[role="menuitem"]:has([data-testid="penIcon"])'))
        menu.rename(new_title)

        menu.wait_history_stable()

        WebDriverWait(driver_browser, 5).until(
            lambda d: any(new_title in i.text.strip() for i in
                          d.find_elements(By.CSS_SELECTOR, "[data-testid='virtuoso-item-list'] a p")),
            "❌ 새 제목이 리스트에 나타나지 않음"
        )

        titles = [i.text.strip() for i in driver_browser.find_elements(
            By.CSS_SELECTOR, "[data-testid='virtuoso-item-list'] a p"
        )]

        assert new_title in titles, "❌ 새 제목이 리스트에 없음"


    # TC-064: 히스토리 삭제 취소
    def test_delete_cancel(self, driver_browser):
        menu = MenuPage(driver_browser)
        item = menu.open_first_menu()
        href = item.get_attribute("href")

        menu.click((By.CSS_SELECTOR, 'li[role="menuitem"]:has([data-testid="trashIcon"])'))
        menu.cancel_dialog()

        hrefs = [i.get_attribute("href") for i in driver_browser.find_elements(
            By.CSS_SELECTOR, "[data-testid='virtuoso-item-list'] a")]
        
        assert href in hrefs, "❌ 원래 세션이 목록에서 사라짐"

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
        
        assert href not in hrefs, "❌ 삭제된 항목이 여전히 리스트에 있음"


class TestHistoryView:

    # TC-065: 세션 로드
    def test_session_load(self, driver_browser):
        page = HistoryPage(driver_browser)
        page.open_first_session()

        # 세션 로드 확인: 첫 메시지 article 존재 여부로 판단
        first_msg = WebDriverWait(driver_browser, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "div[role='article']"))
        )

        assert first_msg is not None, "❌ 세션 로드 후 메시지가 표시되지 않음"


    # TC-066: 본문 스크롤
    def test_chat_scroll(self, driver_browser):
        page = HistoryPage(driver_browser)
        page.open_first_session()

        scroll = page.get_scroller()

        # 스크롤 가능 여부 검사
        h = driver_browser.execute_script("return arguments[0].scrollHeight;", scroll)
        c = driver_browser.execute_script("return arguments[0].clientHeight;", scroll)

        if h <= c:
            pytest.skip("⚠️ 테스트 스킵: 스크롤할 콘텐츠가 부족함")

        # 아래 → 위 스크롤
        driver_browser.execute_script(
            "arguments[0].scrollTop = arguments[0].scrollHeight;", scroll
        )
        driver_browser.execute_script("arguments[0].scrollTop = 0;", scroll)

        WebDriverWait(driver_browser, 5, poll_frequency=0.1).until(
            lambda d: d.execute_script("return arguments[0].scrollTop;", scroll) == 0,
            "❌ 스크롤이 최상단으로 이동하지 않음"
        )

        top = driver_browser.execute_script("return arguments[0].scrollTop;", scroll)
        assert top == 0, "❌ 최상단 위치 검증 실패"
