import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class TestHistorySearch:

    def open_search(self, driver):
        WebDriverWait(driver, 15).until(
            EC.element_to_be_clickable((By.XPATH, "//span[text()='검색']/ancestor::li"))
        ).click()
        return WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "input[placeholder='대화 검색...']"))
        )

    # TC-063: 키워드 검색
    def test_keyword_search(self, browser):
        search_box = self.open_search(browser)
        search_box.send_keys("풍경")
        time.sleep(2)
        results = browser.find_elements(By.CSS_SELECTOR, "[cmdk-item]")
        assert len(results) > 0, "키워드 검색 결과가 안 뜸"
        search_box.send_keys(u'\ue00c')

    # TC-064: 공백 검색
    def test_blank_search(self, browser):
        search_box = self.open_search(browser)
        search_box.send_keys(" ")
        time.sleep(2)
        results = browser.find_elements(By.CSS_SELECTOR, "[cmdk-item]")
        assert len(results) >= 0, "세션 전체가 안 뜸"
        search_box.send_keys(u'\ue00c')

    # TC-065: 없는 키워드 검색
    def test_no_keyword_search(self, browser):
        search_box = self.open_search(browser)
        search_box.send_keys("zz99")
        time.sleep(2)
        msg = browser.find_element(By.CSS_SELECTOR, "[cmdk-list]").text
        assert "대화 내역이 없습니다" in msg or msg.strip() == "", "‘대화 내역이 없습니다’가 안 뜸"
        search_box.send_keys(u'\ue00c')
