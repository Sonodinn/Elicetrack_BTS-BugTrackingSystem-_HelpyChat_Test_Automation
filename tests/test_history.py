import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from src.pages.history_page import HistoryPage, MenuPage
from src.utils import locator


"""
히스토리 생성 및 로드 테스트
"""
class TestHistoryNew:

    # TC-043: 히스토리 생성
    def test_history_create(self, driver_browser):
        page = HistoryPage(driver_browser)
        msg = "안녕하세요"

        page.open_new_chat()
        page.send_message(msg)

        page.wait_message_rendered(msg)
        driver_browser.refresh()
        page.wait_history_contains(msg)

        titles = page.get_titles()
        assert any(msg in t for t in titles), "❌ 제목에 메시지가 포함되지 않음"

    # TC-044: 히스토리 로드
    def test_history_load(self, driver_browser):
        page = HistoryPage(driver_browser)
        titles = page.get_titles()
        assert titles is not None, "❌ 제목 목록이 None임"


"""
히스토리 검색 테스트
"""
class TestHistorySearch:

    # TC-045: 키워드 검색
    def test_search_keyword(self, driver_browser):
        page = HistoryPage(driver_browser)
        box = page.open_search()
        box.send_keys("순창")

        WebDriverWait(driver_browser, 5).until(
            lambda d: len(d.find_elements(*locator.SEARCH_RESULT_ITEM)) > 0
        )
        items = driver_browser.find_elements(*locator.SEARCH_RESULT_ITEM)

        assert len(items) > 0, "❌ 해당 키워드 결과가 없음"

    # TC-046: 공백 검색
    def test_search_blank(self, driver_browser):
        page = HistoryPage(driver_browser)
        box = page.open_search()
        box.send_keys(" ")

        items = driver_browser.find_elements(*locator.SEARCH_RESULT_ITEM)
        assert items is not None, "❌ 아이템 목록이 None임"

    # TC-047: 없는 키워드 검색
    def test_search_no_keyword(self, driver_browser):
        page = HistoryPage(driver_browser)
        box = page.open_search()
        box.send_keys("zz99")

        WebDriverWait(driver_browser, 10).until(
            EC.presence_of_element_located(locator.SEARCH_RESULT_EMPTY)
        )
        empty_items = driver_browser.find_elements(*locator.SEARCH_RESULT_EMPTY)

        assert len(empty_items) > 0, "❌ 없는 키워드인데 empty 항목이 감지되지 않음"


"""
히스토리 리스트 관련 테스트
"""
class TestHistoryList:

    # TC-048: 히스토리 정렬
    def test_history_sort(self, driver_browser):
        page = HistoryPage(driver_browser)
        msg = "반갑습니다"

        page.open_new_chat()
        page.send_message(msg)

        page.wait_message_rendered(msg)
        driver_browser.refresh()
        page.wait_history_contains(msg)

        titles = page.get_titles()
        assert titles[0] == msg, "❌ 최신 히스토리가 리스트 첫 번째에 오지 않음"

    # TC-049: 히스토리 스크롤
    def test_history_scroll(self, driver_browser):
        page = HistoryPage(driver_browser)
        page.scroll_to_bottom()

        items = driver_browser.find_elements(*locator.HISTORY_ITEM)
        assert len(items) > 0, "❌ 히스토리 아이템을 찾을 수 없음"


"""
히스토리 메뉴 동작 테스트 (삭제, 이름 변경 등)
"""
class TestHistoryMenu:

    # TC-050: 히스토리 이름 변경
    @pytest.mark.dependency(depends=["rename"])
    def test_rename(self, driver_browser):
        menu = MenuPage(driver_browser)
        item = menu.open_first_menu()

        old = item.find_element(By.TAG_NAME, "p").text
        new_title = old + "_renamed"

        menu.click(locator.MENU_RENAME_ITEM)
        menu.rename(new_title)
        menu.wait_history_stable()

        driver_browser.refresh()
        
        WebDriverWait(driver_browser, 5).until(
            lambda d: any(
                new_title in i.text.strip()
                for i in d.find_elements(*locator.HISTORY_ITEM_TITLE)
            ),
            "❌ 새 제목이 리스트에 나타나지 않음"
        )

        titles = [
            i.text.strip()
            for i in driver_browser.find_elements(*locator.HISTORY_ITEM_TITLE)
        ]
        assert new_title in titles, "❌ 새 제목이 리스트에 없음"

    # TC-051: 히스토리 이름 변경 취소
    @pytest.mark.dependency(name="rename")
    def test_rename_cancel(self, driver_browser):
        menu = MenuPage(driver_browser)
        item = menu.open_first_menu()

        old_title = item.find_element(By.TAG_NAME, "p").text

        menu.click(locator.MENU_RENAME_ITEM)
        menu.cancel_dialog()

        titles = [
            i.text.strip()
            for i in driver_browser.find_elements(*locator.HISTORY_ITEM_TITLE)
        ]
        assert old_title in titles, "❌ 원래 제목이 유지되지 않음"

    # TC-052: 히스토리 삭제
    @pytest.mark.dependency(depends=["delete"])
    def test_delete(self, driver_browser):
        menu = MenuPage(driver_browser)
        item = menu.open_first_menu()

        href = item.get_attribute("href")

        menu.click(locator.MENU_DELETE_ITEM)
        menu.delete()
        menu.wait_item_deleted(href)

        hrefs = [
            i.get_attribute("href")
            for i in driver_browser.find_elements(*locator.HISTORY_ITEM)
        ]
        assert href not in hrefs, "❌ 삭제된 항목이 여전히 리스트에 있음"

    # TC-064: 히스토리 삭제 취소
    @pytest.mark.dependency(name="delete")
    def test_delete_cancel(self, driver_browser):
        menu = MenuPage(driver_browser)
        item = menu.open_first_menu()
        href = item.get_attribute("href")

        menu.click(locator.MENU_DELETE_ITEM)
        menu.cancel_dialog()

        hrefs = [
            i.get_attribute("href")
            for i in driver_browser.find_elements(*locator.HISTORY_ITEM)
        ]
        assert href in hrefs, "❌ 원래 세션이 목록에서 사라짐"


"""
세션 상세 화면 테스트
"""
class TestHistoryView:

    # TC-054: 세션 로드
    def test_session_load(self, driver_browser):
        page = HistoryPage(driver_browser)
        page.open_first_session()

        first_msg = WebDriverWait(driver_browser, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "div[role='article']"))
        )
        assert first_msg is not None, "❌ 세션 로드 후 메시지가 표시되지 않음"

    # TC-055: 본문 스크롤
    def test_chat_scroll(self, driver_browser):
        page = HistoryPage(driver_browser)

        page.open_new_chat()
        page.send_message("팬케이크 레시피")
        page.wait_response_done()

        scroll = page.get_scroller(timeout=15)

        h = driver_browser.execute_script("return arguments[0].scrollHeight;", scroll)
        c = driver_browser.execute_script("return arguments[0].clientHeight;", scroll)
        assert h > c, "❌ 스크롤바가 생성되지 않음"

        driver_browser.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight;", scroll)
        driver_browser.execute_script("arguments[0].scrollTop = 0;", scroll)

        WebDriverWait(driver_browser, 5).until(
            lambda d: d.execute_script("return arguments[0].scrollTop;", scroll) == 0,
            "❌ 스크롤이 최상단으로 이동하지 않음"
        )
        assert driver_browser.execute_script(
            "return arguments[0].scrollTop;", scroll
        ) == 0
