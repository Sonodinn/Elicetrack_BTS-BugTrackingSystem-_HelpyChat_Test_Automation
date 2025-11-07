import time
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import StaleElementReferenceException

class TestHistorySearch:

    def open_search(self, driver):
        for _ in range(2):
            try:
                WebDriverWait(driver, 10).until(
                    EC.element_to_be_clickable((By.XPATH, "//span[text()='검색']/ancestor::li"))
                ).click()
                return WebDriverWait(driver, 5).until(
                    EC.presence_of_element_located((By.CSS_SELECTOR, "input[placeholder='대화 검색...']"))
                )
            except StaleElementReferenceException:
                time.sleep(1)
        return None

    # TC-055: 히스토리 검색 - 키워드 검색
    def test_keyword_search(self, browser):
        box = self.open_search(browser)
        box.send_keys("test")
        time.sleep(2)
        assert browser.find_elements(By.CSS_SELECTOR, "[cmdk-item]"), "키워드 검색 결과 없음"
        box.send_keys(Keys.ESCAPE)


    # TC-056: 채팅 히스토리 - 히스토리 검색 - 공백 검색
    def test_blank_search(self, browser):
        box = self.open_search(browser)
        box.send_keys(" ")
        time.sleep(2)
        assert browser.find_elements(By.CSS_SELECTOR, "[cmdk-item]"), "세션 전체 표시 안 됨"
        box.send_keys(Keys.ESCAPE)

    # TC-057: 채팅 히스토리 - 히스토리 검색 - 없는 키워드 검색
    def test_no_keyword_search(self, browser):
        box = self.open_search(browser)
        box.send_keys("zz99")
        time.sleep(2)
        msg = browser.find_element(By.CSS_SELECTOR, "[cmdk-list]").text
        assert "대화 내역이 없습니다" in msg or msg.strip() == "", "‘대화 내역이 없습니다’ 문구 안 뜸"
        box.send_keys(Keys.ESCAPE)
