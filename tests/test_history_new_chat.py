import time
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import StaleElementReferenceException


class TestHistoryNewChat:

    def open_new_chat(self, driver_browser):
        """[새 대화] 아이콘 클릭 후 입력창 표시"""
        for _ in range(3):
            try:
                # [새 대화] 메뉴 (아이콘 기준) 클릭
                new_chat_icon = WebDriverWait(driver_browser, 15).until(
                    EC.element_to_be_clickable((By.CSS_SELECTOR, "svg[data-icon='pen-to-square']"))
                )
                driver_browser.execute_script("arguments[0].closest('li,div').click();", new_chat_icon)
                time.sleep(1)

                # 메시지 입력창 로드 대기
                return WebDriverWait(driver_browser, 10).until(
                    EC.presence_of_element_located((By.CSS_SELECTOR, "#message-composer textarea"))
                )
            except StaleElementReferenceException:
                time.sleep(1)
        raise Exception("새 대화 버튼 클릭 실패")

    # TC-054: 채팅 히스토리 – 새 대화 – 세션 생성
    def test_create_chat(self, driver_browser):
        msg = "test 1"
        chat_input = self.open_new_chat(driver_browser)
        ActionChains(driver_browser).click(chat_input).send_keys(msg).send_keys(Keys.ENTER).perform()

        # 메시지 표시 대기
        WebDriverWait(driver_browser, 20).until(
            EC.presence_of_element_located((By.XPATH, f"//div[@role='article' and contains(., '{msg}')]"))
        )

        # 히스토리 목록 반영 확인
        def history_updated(driver_browser):
            try:
                items = driver_browser.find_elements(By.CSS_SELECTOR, "[data-testid='virtuoso-item-list'] a p")
                return any(msg in i.text for i in items if i.text.strip())
            except StaleElementReferenceException:
                return False

        WebDriverWait(driver_browser, 30).until(history_updated)
        assert history_updated(driver_browser), "새 세션이 목록에 표시되지 않음"

    # TC-058: 채팅 히스토리 – 대화 목록 – 기본 정렬
    def test_chat_sort(self, driver_browser):
        msg = "test 2"
        chat_input = self.open_new_chat(driver_browser)

        def get_titles(driver_browser):
            try:
                return [
                    i.text.strip()
                    for i in driver_browser.find_elements(By.CSS_SELECTOR, "[data-testid='virtuoso-item-list'] a p")
                    if i.text.strip()
                ]
            except StaleElementReferenceException:
                return []

        old_titles = get_titles(driver_browser)
        ActionChains(driver_browser).click(chat_input).send_keys(msg).send_keys(Keys.ENTER).perform()

        # 목록 갱신 대기
        def top_is_new(driver_browser):
            titles = get_titles(driver_browser)
            return len(titles) > 0 and titles[0] == msg

        WebDriverWait(driver_browser, 30).until(top_is_new)
        new_titles = get_titles(driver_browser)
        assert new_titles[0] == msg, "새 세션이 목록 최상단에 표시되지 않음"
