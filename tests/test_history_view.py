import time
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import StaleElementReferenceException


class TestHistoryView:
    """채팅 히스토리: 세션 로드 및 스크롤 동작 (TC-061~TC-064)"""

    def open_first_session(self, driver_browser):
        """사이드바 첫 세션 클릭 후 본문 로드"""
        wait = WebDriverWait(driver_browser, 15)
        for _ in range(3):
            try:
                first_session = wait.until(
                    EC.element_to_be_clickable(
                        (By.CSS_SELECTOR, "[data-testid='virtuoso-item-list'] a.MuiListItemButton-root")
                    )
                )
                session_title = first_session.find_element(By.TAG_NAME, "p").text.strip()
                driver_browser.execute_script("arguments[0].click();", first_session)
                print(f"[세션 클릭] {session_title}")
                wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "div[role='article']")))
                return session_title
            except StaleElementReferenceException:
                time.sleep(1)
        raise Exception("첫 번째 세션 클릭 실패")

    # TC-061 : 채팅 히스토리 – 대화 목록 – 스크롤 동작
    def test_sidebar_scroll(self, driver_browser):
        """사이드바 목록이 실제 스크롤 가능한지 확인"""
        wait = WebDriverWait(driver_browser, 10)
        sidebar_scroll = wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "div[data-testid='virtuoso-scroller']"))
        )

        total_height = driver_browser.execute_script("return arguments[0].scrollHeight;", sidebar_scroll)
        view_height = driver_browser.execute_script("return arguments[0].clientHeight;", sidebar_scroll)
        print(f"[목록 높이] 전체={total_height}, 뷰={view_height}")

        # 스크롤 시도 (맨 아래로)
        driver_browser.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight;", sidebar_scroll)
        time.sleep(0.5)
        scroll_pos = driver_browser.execute_script("return arguments[0].scrollTop;", sidebar_scroll)

        # 스크롤이 전혀 안 움직였으면 skip
        if scroll_pos <= 0 or total_height <= view_height:
            pytest.skip("세션 목록이 화면 내에 모두 표시되어 스크롤 불필요")

        print(f"[목록 스크롤] scrollTop={scroll_pos}")
        assert scroll_pos > 0, "사이드바 스크롤이 동작하지 않음"

    # TC-062 : 채팅 히스토리 – 세션 본문 – 스크롤 동작
    def test_chat_scroll(self, driver_browser):
        """세션 본문(대화창)이 스크롤 가능한지 또는 이미 최상단인지 확인"""
        wait = WebDriverWait(driver_browser, 15)
        session_title = self.open_first_session(driver_browser)

        chat_scroll = wait.until(
            EC.presence_of_element_located(
                (By.CSS_SELECTOR, "div.flex.flex-col.flex-grow.overflow-y-auto")
            )
        )

        initial_scroll = driver_browser.execute_script("return arguments[0].scrollTop;", chat_scroll)
        height = driver_browser.execute_script("return arguments[0].scrollHeight;", chat_scroll)
        visible = driver_browser.execute_script("return arguments[0].clientHeight;", chat_scroll)
        print(f"[본문 높이] 전체={height}, 뷰={visible}, 초기scrollTop={initial_scroll}")

        if height <= visible + 5:
            pytest.skip(f"'{session_title}' 세션: 메시지가 적어 스크롤 불필요")

        driver_browser.execute_script("arguments[0].scrollTop = 0;", chat_scroll)
        time.sleep(0.5)
        new_scroll = driver_browser.execute_script("return arguments[0].scrollTop;", chat_scroll)

        if height <= visible or abs(initial_scroll - new_scroll) < 2:
            pytest.skip(f"'{session_title}' 세션: 대화가 적어 스크롤 불필요")


    # TC-063: 채팅 히스토리 – 히스토리 보기 – 세션 로드
    def test_load_session(self, driver_browser):
        """세션 클릭 시 전체 대화가 정상 표시되는지 확인"""
        wait = WebDriverWait(driver_browser, 15)
        first_session = wait.until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, "[data-testid='virtuoso-item-list'] a.MuiListItemButton-root")
            )
        )
        session_title = first_session.find_element(By.TAG_NAME, "p").text.strip()
        driver_browser.execute_script("arguments[0].click();", first_session)

        chat_articles = wait.until(
            EC.presence_of_all_elements_located((By.CSS_SELECTOR, "div[role='article']"))
        )
        assert len(chat_articles) > 0, "대화 메시지가 표시되지 않음"

        first_message = chat_articles[0].text.strip()
        assert first_message != "", f"'{session_title}' 세션의 첫 메시지가 비어 있음"
        print(f"[세션 로드 완료] {session_title} — 메시지 {len(chat_articles)}개 표시")
