import time
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import StaleElementReferenceException


class TestHistorySearch:

    def open_search(self, driver):
        """[검색] 클릭 후 검색창 표시"""
        for _ in range(3):
            try:
                # 사이드바 검색 메뉴 클릭
                WebDriverWait(driver, 10).until(
                    EC.element_to_be_clickable((By.XPATH, "//span[text()='검색']/ancestor::li"))
                ).click()

                # 검색창 로드 대기
                return WebDriverWait(driver, 5).until(
                    EC.presence_of_element_located((By.CSS_SELECTOR, "input[placeholder='대화 검색...']"))
                )
            except StaleElementReferenceException:
                time.sleep(1)
        raise Exception("검색창 로드 실패")

    # TC-055: 채팅 히스토리 - 히스토리 검색 - 키워드 검색
    def test_keyword_search(self, driver):
        search_box = self.open_search(driver)
        search_box.send_keys("test")
        time.sleep(2)
        assert driver.find_elements(By.CSS_SELECTOR, "[cmdk-item]"), "검색 결과가 표시되지 않음"
        search_box.send_keys(Keys.ESCAPE)

    # TC-056: 채팅 히스토리 - 히스토리 검색 - 공백 검색
    def test_blank_search(self, driver):
        search_box = self.open_search(driver)
        search_box.send_keys(" ")
        time.sleep(2)
        assert driver.find_elements(By.CSS_SELECTOR, "[cmdk-item]"), "공백 검색 시 전체 목록이 표시되지 않음"
        search_box.send_keys(Keys.ESCAPE)

    # TC-057: 채팅 히스토리 - 히스토리 검색 - 없는 키워드 검색
    def test_no_keyword_search(self, driver):
        search_box = self.open_search(driver)
        search_box.send_keys("zz99")
        time.sleep(2)

        msg = driver.find_element(By.CSS_SELECTOR, "[cmdk-list]").text
        assert "대화 내역이 없습니다" in msg or msg.strip() == "", "'대화 내역이 없습니다' 문구가 표시되지 않음"
        search_box.send_keys(Keys.ESCAPE)
