# ============================================
#  test_history.py - FULL REFACTORED VERSION
# ============================================

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import StaleElementReferenceException, TimeoutException


# ==========================================================
# 공통 유틸: 명시적 대기 헬퍼
# ==========================================================

def wait_until_clickable(driver, locator, timeout=15):
    return WebDriverWait(driver, timeout).until(
        EC.element_to_be_clickable(locator)
    )

def wait_until_visible(driver, locator, timeout=15):
    return WebDriverWait(driver, timeout).until(
        EC.visibility_of_element_located(locator)
    )

def wait_until_present(driver, locator, timeout=15):
    return WebDriverWait(driver, timeout).until(
        EC.presence_of_element_located(locator)
    )

def wait_js_stable(driver, element, timeout=10):
    """DOM 갱신 중 scrollHeight, clientHeight가 계속 변하는 현상 방지"""
    WebDriverWait(driver, timeout).until(
        lambda d: d.execute_script("return arguments[0].scrollHeight;", element) > 0
    )
    WebDriverWait(driver, timeout).until(
        lambda d: d.execute_script("return arguments[0].clientHeight;", element) > 0
    )


# ==========================================================
# 공통 유틸: 히스토리 목록 안정화
# ==========================================================

def get_history_titles(driver):
    elems = driver.find_elements(By.CSS_SELECTOR, "[data-testid='virtuoso-item-list'] a p")
    return [e.text.strip() for e in elems if e.text.strip()]


def get_history_items(driver):
    return driver.find_elements(By.CSS_SELECTOR, "[data-testid='virtuoso-item-list'] a")


# ==========================================================
# 공통 유틸: 첫 번째 세션 클릭
# ==========================================================

def open_first_session(driver):
    wait = WebDriverWait(driver, 15)

    for _ in range(3):
        try:
            first = wait.until(
                EC.element_to_be_clickable(
                    (By.CSS_SELECTOR, "[data-testid='virtuoso-item-list'] a.MuiListItemButton-root")
                )
            )
            session_title = first.find_element(By.TAG_NAME, "p").text.strip()

            driver.execute_script("arguments[0].click();", first)

            # 본문 로드 대기
            wait.until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "div[role='article']"))
            )
            return session_title

        except StaleElementReferenceException:
            continue

    raise Exception("❌ 첫 번째 세션을 클릭할 수 없음")


# ==========================================================
# 공통 유틸: 첫 번째 세션 메뉴 열기
# ==========================================================

def open_first_menu(driver):
    wait = WebDriverWait(driver, 15)

    for _ in range(3):
        try:
            items = get_history_items(driver)

            if not items:
                raise Exception("❌ 세션이 하나도 없음")

            first_item = items[0]

            # scroll 안정화
            scroll_area = driver.find_element(By.CSS_SELECTOR, "[data-testid='virtuoso-scroller']")
            driver.execute_script("arguments[0].scrollTop = 0;", scroll_area)

            # 메뉴 버튼 강제 노출
            driver.execute_script("""
                const btn = arguments[0].querySelector('.menu-button button');
                if(btn){
                    btn.style.opacity='1';
                    btn.style.visibility='visible';
                    btn.style.pointerEvents='auto';
                }
            """, first_item)

            menu_button = first_item.find_element(By.CSS_SELECTOR, ".menu-button button")
            driver.execute_script("arguments[0].click();", menu_button)

            title = first_item.find_element(By.TAG_NAME, "p").text.strip()
            href = first_item.get_attribute("href").strip()
            return title, href

        except StaleElementReferenceException:
            continue

    raise Exception("❌ 첫 번째 메뉴 열기 실패")


# ==========================================================
# TC-054 / TC-058 : 새 대화
# ==========================================================

class TestHistoryNewChat:

    def open_new_chat(self, driver):
        for _ in range(3):
            try:
                icon = wait_until_clickable(driver, (By.CSS_SELECTOR, "svg[data-icon='pen-to-square']"))
                driver.execute_script("arguments[0].closest('li,div').click();", icon)

                textarea = wait_until_present(driver, (By.CSS_SELECTOR, "#message-composer textarea"))
                return textarea

            except StaleElementReferenceException:
                continue

        raise Exception("❌ 새 대화 버튼 클릭 실패")

    # TC-054
    def test_create_chat(self, driver_browser):
        msg = "test 1"

        chat_input = self.open_new_chat(driver_browser)
        ActionChains(driver_browser).click(chat_input).send_keys(msg, Keys.ENTER).perform()

        # 메시지 도착 대기 (Virtuoso 구조 반영)
        def message_arrived(d):
            articles = d.find_elements(By.CSS_SELECTOR, "div[role='article']")
            if not articles:
                return False
            text = articles[-1].text
            return msg in text

        assert WebDriverWait(driver_browser, 30).until(message_arrived), \
            "❌ 테스트 실패: 메시지가 본문에 표시되지 않음"


    # TC-058
    def test_chat_sort(self, driver_browser):
        msg = "test 2"

        chat_input = self.open_new_chat(driver_browser)
        ActionChains(driver_browser).click(chat_input).send_keys(msg, Keys.ENTER).perform()

        # 제목 목록 읽는 헬퍼
        def get_titles(d):
            return [
                i.text.strip()
                for i in d.find_elements(By.CSS_SELECTOR, "[data-testid='virtuoso-item-list'] a p")
                if i.text.strip()
            ]

        # 최상단이 새 세션인지 확인
        def top_is_new(d):
            titles = get_titles(d)
            if not titles:
                return False
            return titles[0].startswith(msg)

        assert WebDriverWait(driver_browser, 40).until(top_is_new), \
            "❌ 테스트 실패: 새 세션이 히스토리 최상단으로 정렬되지 않음"



# ==========================================================
# TC-055 / 056 / 057 : 검색
# ==========================================================

class TestHistorySearch:

    def open_search(self, driver):
        for _ in range(3):
            try:
                icon = wait_until_clickable(driver, (By.CSS_SELECTOR, "svg[data-icon='magnifying-glass']"))
                driver.execute_script("arguments[0].closest('li,div').click();", icon)

                search_box = wait_until_visible(driver, (By.CSS_SELECTOR, "input[placeholder='대화 검색...']"))
                search_box.send_keys(Keys.CONTROL, "a")
                search_box.send_keys(Keys.BACKSPACE)
                return search_box

            except StaleElementReferenceException:
                continue

        raise Exception("❌ 검색창 열기 실패")

    # TC-055
    def test_keyword_search(self, driver_browser):
        box = self.open_search(driver_browser)
        box.send_keys("test")

        # 검색 결과 존재해야 함
        def has_items(d):
            items = d.find_elements(By.CSS_SELECTOR, "[cmdk-item]")
            return len(items) > 0

        assert WebDriverWait(driver_browser, 10).until(has_items)

    # TC-056
    def test_blank_search(self, driver_browser):
        box = self.open_search(driver_browser)

        # 공백 검색 (debounce 발생)
        box.send_keys(" ")

        # debounce + Virtuoso 렌더링 완전 대기 (약 500~800ms)
        WebDriverWait(driver_browser, 2).until(lambda d: True)

        def has_items(d):
            items = d.find_elements(By.CSS_SELECTOR, "[cmdk-item]")
            return len(items) > 0

        assert WebDriverWait(driver_browser, 20).until(has_items), \
            "❌ 테스트 실패: 공백 검색 시 전체 목록이 표시되지 않음"


    # TC-057
    def test_no_keyword_search(self, driver_browser):
        box = self.open_search(driver_browser)
        box.send_keys("zz99")

        def empty_message(d):
            text = d.find_element(By.CSS_SELECTOR, "[cmdk-list]").text
            return "대화 내역이 없습니다" in text or text.strip() == ""

        assert WebDriverWait(driver_browser, 10).until(empty_message)


# ==========================================================
# TC-059 / 060 / 061 : 메뉴 (이름 변경, 삭제)
# ==========================================================

class TestHistoryMenu:

    # TC-062 (재명명 취소)
    def test_cancel_rename_chat(self, driver_browser):
        wait = WebDriverWait(driver_browser, 15)
        title, href = open_first_menu(driver_browser)

        rename_icon = wait_until_clickable(driver_browser, (By.CSS_SELECTOR, "svg[data-icon='pen']"))
        driver_browser.execute_script("arguments[0].closest('li').click();", rename_icon)

        input_box = wait_until_present(driver_browser, (By.CSS_SELECTOR, "input[type='text']"))
        input_box.send_keys(Keys.CONTROL, "a")
        input_box.send_keys(Keys.BACKSPACE)
        input_box.send_keys(title + "_cancel")

        cancel_btn = wait_until_clickable(
            driver_browser,
            (By.CSS_SELECTOR, ".MuiDialogActions-root button.MuiButton-containedInherit"),
        )
        cancel_btn.click()

        # 팝업 사라졌는지 확인
        WebDriverWait(driver_browser, 10).until(
            EC.invisibility_of_element_located((By.CSS_SELECTOR, ".MuiDialogActions-root"))
        )

        titles = get_history_titles(driver_browser)
        assert title in titles

    # TC-061 (이름 변경)
    def test_rename_chat(self, driver_browser):
        wait = WebDriverWait(driver_browser, 15)
        title, href = open_first_menu(driver_browser)

        rename_icon = wait_until_clickable(driver_browser, (By.CSS_SELECTOR, "svg[data-icon='pen']"))
        driver_browser.execute_script("arguments[0].closest('li').click();", rename_icon)

        input_box = wait_until_present(driver_browser, (By.CSS_SELECTOR, "input[type='text']"))

        new_name = title + "_renamed"

        input_box.send_keys(Keys.CONTROL, "a")
        input_box.send_keys(Keys.BACKSPACE)
        input_box.send_keys(new_name)
        input_box.send_keys(Keys.ENTER)

        def renamed(d):
            return new_name in get_history_titles(d)

        assert WebDriverWait(driver_browser, 20).until(renamed)

    # TC-060 (삭제 취소)
    def test_cancel_delete_chat(self, driver_browser):
        wait = WebDriverWait(driver_browser, 15)
        title, href = open_first_menu(driver_browser)

        delete_icon = wait_until_clickable(driver_browser, (By.CSS_SELECTOR, "svg[data-icon='trash']"))
        driver_browser.execute_script("arguments[0].closest('li').click();", delete_icon)

        cancel_btn = wait_until_clickable(
            driver_browser,
            (By.CSS_SELECTOR, ".MuiDialogActions-root button.MuiButton-containedInherit")
        )
        cancel_btn.click()

        WebDriverWait(driver_browser, 10).until(
            EC.invisibility_of_element_located((By.CSS_SELECTOR, ".MuiDialogActions-root"))
        )

        hrefs = [i.get_attribute("href").strip() for i in get_history_items(driver_browser)]
        assert href in hrefs

    # TC-059 (삭제)
    def test_delete_chat(self, driver_browser):
        wait = WebDriverWait(driver_browser, 15)
        title, href = open_first_menu(driver_browser)

        delete_icon = wait_until_clickable(driver_browser, (By.CSS_SELECTOR, "svg[data-icon='trash']"))
        driver_browser.execute_script("arguments[0].closest('li').click();", delete_icon)

        confirm = wait_until_clickable(
            driver_browser,
            (By.CSS_SELECTOR, ".MuiDialogActions-root button.MuiButton-containedError")
        )
        confirm.click()

        def deleted(d):
            hrefs = [i.get_attribute("href").strip() for i in get_history_items(d)]
            return href not in hrefs

        assert WebDriverWait(driver_browser, 20).until(deleted)


# ==========================================================
# TC-061 / TC-062 : 스크롤
# ==========================================================

class TestHistoryScroll:

    # 세션 본문 스크롤
    def test_chat_scroll(self, driver_browser):

        title = open_first_session(driver_browser)

        chat_scroll = wait_until_present(
            driver_browser,
            (By.CSS_SELECTOR, "div.flex.flex-col.flex-grow.overflow-y-auto")
        )

        wait_js_stable(driver_browser, chat_scroll)

        total = driver_browser.execute_script("return arguments[0].scrollHeight;", chat_scroll)
        visible = driver_browser.execute_script("return arguments[0].clientHeight;", chat_scroll)

        if total <= visible + 15:
            pytest.skip("메시지가 적어서 스크롤 불필요")

        initial = driver_browser.execute_script("return arguments[0].scrollTop;", chat_scroll)
        driver_browser.execute_script("arguments[0].scrollTop = 0;", chat_scroll)

        def moved(d):
            pos = d.execute_script("return arguments[0].scrollTop;", chat_scroll)
            return abs(pos - initial) > 1

        assert WebDriverWait(driver_browser, 10).until(moved)

    # 사이드바 스크롤
    def test_sidebar_scroll(self, driver_browser):
        sidebar = wait_until_present(
            driver_browser,
            (By.CSS_SELECTOR, "div[data-testid='virtuoso-scroller']")
        )

        wait_js_stable(driver_browser, sidebar)

        total = driver_browser.execute_script("return arguments[0].scrollHeight;", sidebar)
        visible = driver_browser.execute_script("return arguments[0].clientHeight;", sidebar)

        if total <= visible + 10:
            pytest.skip("세션이 적어서 스크롤 불필요")

        driver_browser.execute_script(
            "arguments[0].scrollTop = arguments[0].scrollHeight;", sidebar
        )

        def scrolled(d):
            pos = d.execute_script("return arguments[0].scrollTop;", sidebar)
            return pos > 0

        assert WebDriverWait(driver_browser, 10).until(scrolled)
