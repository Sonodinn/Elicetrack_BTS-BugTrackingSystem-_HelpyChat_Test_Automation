from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import StaleElementReferenceException

# 공통 유틸
class CommonHistoryActions:

    # 기본 Wait 함수 
    def wait(self, driver, timeout=10):
        return WebDriverWait(driver, timeout)

    # 공통: 새 대화 열기 
    def open_new_chat(self, driver):
        """
        HTML 기반 정확한 셀렉터:
        //span[text()='새 대화']/ancestor::div[@role='button']
        """
        btn = self.wait(driver).until(
            EC.element_to_be_clickable(
                (By.XPATH, "//span[text()='새 대화']/ancestor::div[@role='button']")
            )
        )
        driver.execute_script("arguments[0].click();", btn)
        return self.wait_chat_input(driver)

    # 메시지 입력창 대기 
    def wait_chat_input(self, driver):
        return self.wait(driver).until(
            EC.element_to_be_clickable((
                By.CSS_SELECTOR, "#message-composer textarea.MuiInputBase-input"
            ))
        )


    # 메시지 전송 
    def send_message(self, driver, chat_input, msg):
        ActionChains(driver).click(chat_input).send_keys(msg, Keys.ENTER).perform()

    # 메시지 렌더 확인 
    def wait_message_rendered(self, driver, msg):
        def _check(_):
            bubbles = driver.find_elements(By.CSS_SELECTOR, "div[role='article']")
            if not bubbles:
                return False
            last = bubbles[-1].text.strip()
            return msg in last
        self.wait(driver, 20).until(_check)


    # 히스토리 타이틀 읽기 
    def get_history_titles(self, driver):
        try:
            elems = driver.find_elements(
                By.CSS_SELECTOR,
                "[data-testid='virtuoso-item-list'] p"
            )
            return [e.text.strip() for e in elems if e.text.strip()]
        except StaleElementReferenceException:
            return []

    # 히스토리 목록에 특정 텍스트 포함 대기 
    def wait_history_contains(self, driver, msg):
        def _check(_):
            return any(msg in t for t in self.get_history_titles(driver))
        self.wait(driver, 20).until(_check)

    # 최상단 정렬 확인 
    def wait_top_title(self, driver, msg):
        def _check(_):
            titles = self.get_history_titles(driver)
            if not titles:
                return False
            if msg not in titles:
                return False
            return titles[0] == msg
        self.wait(driver, 20).until(_check)

    # 검색창 열기 
    def open_search(self, driver):
        btn = self.wait(driver).until(
            EC.element_to_be_clickable(
                (By.XPATH, "//span[text()='검색']/ancestor::div[@role='button']")
            )
        )
        driver.execute_script("arguments[0].click();", btn)

        search = self.wait(driver).until(
            EC.presence_of_element_located(
                (By.CSS_SELECTOR, "input[placeholder='대화 검색...']")
            )
        )
        search.send_keys(Keys.CONTROL, "a")
        search.send_keys(Keys.BACKSPACE)
        return search

    # 첫 번째 히스토리 아이템 찾기 
    def get_first_history_item(self, driver):
        """
        구조:
        <div data-testid="virtuoso-item-list">
          <a ...> 세션1 </a>
        """
        return self.wait(driver).until(
            EC.presence_of_element_located(
                (By.CSS_SELECTOR, "[data-testid='virtuoso-item-list'] a")
            )
        )

    # 메뉴 버튼 클릭 
    def open_session_menu(self, driver, item):
        """
        HTML:
        <div class="menu-button">
          <button>...</button>
        </div>
        """
        driver.execute_script("""
            const btn = arguments[0].querySelector('.menu-button button');
            if (btn) {
                btn.style.opacity = '1';
                btn.style.visibility = 'visible';
                btn.style.pointerEvents = 'auto';
            }
        """, item)

        menu_btn = item.find_element(By.CSS_SELECTOR, ".menu-button button")
        driver.execute_script("arguments[0].click();", menu_btn)

    # 사이드바 스크롤러 
    def get_sidebar_scroller(self, driver):
        return self.wait(driver).until(
            EC.presence_of_element_located(
                (By.CSS_SELECTOR, "[data-testid='virtuoso-scroller']")
            )
        )

class TestHistoryView(CommonHistoryActions):

    # TC-054: 새 채팅 시작 – 세션 생성
    def test_create_chat(self, driver_browser):
        msg = "test 1"

        chat_input = self.open_new_chat(driver_browser)
        self.send_message(driver_browser, chat_input, msg)

        self.wait_message_rendered(driver_browser, msg)
        self.wait_history_contains(driver_browser, msg)

        assert True

    # TC-058: 히스토리 – 초기 로드
    def test_history_initial_load(self, driver_browser):
        self.wait(driver_browser).until(
            EC.presence_of_element_located(
                (By.CSS_SELECTOR, "[data-testid='virtuoso-item-list']")
            )
        )

        titles = self.get_history_titles(driver_browser)
        assert titles is not None  # 오류 검출 목적

    # TC-059: 기본 정렬
    def test_chat_sort(self, driver_browser):
        msg = "test 2"

        chat_input = self.open_new_chat(driver_browser)
        self.send_message(driver_browser, chat_input, msg)

        self.wait_message_rendered(driver_browser, msg)
        self.wait_history_contains(driver_browser, msg)
        self.wait_top_title(driver_browser, msg)

        titles = self.get_history_titles(driver_browser)
        assert titles[0] == msg

class TestHistorySearch(CommonHistoryActions):

    # TC-055: 키워드 검색
    def test_keyword_search(self, driver_browser):
        search = self.open_search(driver_browser)
        search.send_keys("test")

        result = self.wait(driver_browser).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "[cmdk-item]"))
        )
        assert result

    # TC-056: 공백 검색
    def test_blank_search(self, driver_browser):
        search = self.open_search(driver_browser)
        search.send_keys(" ")

        self.wait(driver_browser).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "[cmdk-item]"))
        )
        assert True

    # TC-057: 없는 키워드
    def test_no_keyword_search(self, driver_browser):
        search = self.open_search(driver_browser)
        search.send_keys("zz99")

        # 리스트 DOM 나타날 때까지
        self.wait(driver_browser).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "[cmdk-list]"))
        )

        # 결과 없는지 구조적으로 판단
        items = driver_browser.find_elements(By.CSS_SELECTOR, "[cmdk-item]")
        assert len(items) == 0

class TestHistoryMenu(CommonHistoryActions):

    # 공통: 첫 번째 세션의 메뉴 열기
    def open_first_menu(self, driver):
        item = self.get_first_history_item(driver)
        title = item.find_element(By.TAG_NAME, "p").text.strip()
        href = item.get_attribute("href")

        self.open_session_menu(driver, item)
        return title, href

    # TC-061: 이름 변경
    def test_rename_chat(self, driver_browser):
        title, href = self.open_first_menu(driver_browser)

        rename = self.wait(driver_browser).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "svg[data-icon='pen']"))
        )
        driver_browser.execute_script("arguments[0].closest('li').click();", rename)

        box = self.wait(driver_browser).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='text']"))
        )

        new_name = f"{title}_renamed"
        box.send_keys(Keys.CONTROL, "a", Keys.BACKSPACE)
        box.send_keys(new_name)
        box.submit()

        self.wait_history_contains(driver_browser, new_name)

    # TC-062: 이름 변경 취소
    def test_cancel_rename(self, driver_browser):
        title, href = self.open_first_menu(driver_browser)

        rename = self.wait(driver_browser).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "svg[data-icon='pen']"))
        )
        driver_browser.execute_script("arguments[0].closest('li').click();", rename)

        box = self.wait(driver_browser).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='text']"))
        )
        box.send_keys(Keys.CONTROL, "a", Keys.BACKSPACE)
        box.send_keys(f"{title}_cancel")

        cancel = self.wait(driver_browser).until(
            EC.element_to_be_clickable((
                By.CSS_SELECTOR,
                ".MuiDialogActions-root button.MuiButton-containedInherit"
            ))
        )
        cancel.click()

        titles = self.get_history_titles(driver_browser)
        assert title in titles

    # TC-063: 세션 삭제 취소
    def test_cancel_delete(self, driver_browser):
        title, href = self.open_first_menu(driver_browser)

        delete = self.wait(driver_browser).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "svg[data-icon='trash']"))
        )
        driver_browser.execute_script("arguments[0].closest('li').click();", delete)

        cancel = self.wait(driver_browser).until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, ".MuiDialogActions-root button.MuiButton-containedInherit")
            )
        )
        cancel.click()

        def still_exists(_):
            hrefs = [
                i.get_attribute("href")
                for i in driver_browser.find_elements(By.CSS_SELECTOR, "[data-testid='virtuoso-item-list'] a")
            ]
            return href in hrefs

        self.wait(driver_browser).until(still_exists)

    # TC-064: 세션 삭제
    def test_delete_chat(self, driver_browser):
        title, href = self.open_first_menu(driver_browser)

        delete = self.wait(driver_browser).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "svg[data-icon='trash']"))
        )
        driver_browser.execute_script("arguments[0].closest('li').click();", delete)

        confirm = self.wait(driver_browser).until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, ".MuiDialogActions-root button.MuiButton-containedError")
            )
        )
        confirm.click()

        def deleted(_):
            hrefs = [
                i.get_attribute("href")
                for i in driver_browser.find_elements(By.CSS_SELECTOR, "[data-testid='virtuoso-item-list'] a")
            ]
            return href not in hrefs

        self.wait(driver_browser).until(deleted)

class TestHistoryScroll(CommonHistoryActions):

    # TC-065: 본문 스크롤
    def test_chat_scroll(self, driver_browser):
        item = self.get_first_history_item(driver_browser)
        driver_browser.execute_script("arguments[0].click();", item)

        scroll = self.wait(driver_browser).until(
            EC.presence_of_element_located(
                (By.CSS_SELECTOR, "div.flex.flex-col.flex-grow.overflow-y-auto")
            )
        )

        total = driver_browser.execute_script("return arguments[0].scrollHeight;", scroll)
        visible = driver_browser.execute_script("return arguments[0].clientHeight;", scroll)

        if total <= visible + 10:
            assert True
            return

        driver_browser.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight;", scroll)

        def moved(_):
            pos = driver_browser.execute_script("return arguments[0].scrollTop;", scroll)
            return pos > 0

        self.wait(driver_browser).until(moved)

    # TC-066: 사이드바 스크롤
    def test_sidebar_scroll(self, driver_browser):
        sidebar = self.get_sidebar_scroller(driver_browser)

        total = driver_browser.execute_script("return arguments[0].scrollHeight;", sidebar)
        visible = driver_browser.execute_script("return arguments[0].clientHeight;", sidebar)

        if total <= visible + 10:
            assert True
            return

        driver_browser.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight;", sidebar)

        def moved(_):
            pos = driver_browser.execute_script("return arguments[0].scrollTop;", sidebar)
            return pos > 0

        self.wait(driver_browser).until(moved)
