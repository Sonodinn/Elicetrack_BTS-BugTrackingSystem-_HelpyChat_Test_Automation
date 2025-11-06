import pytest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from src.pages.login_page import login_Page
# 테스트페이지: https://qatrack.elice.io/ai-helpy-chat



class Test_account_funtions:
    # TC_001
    def test_credit_check(self, browser):
        login_page = login_Page(browser)
        login_page.login()
        time.sleep(3)

        credit_button = WebDriverWait(browser, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "a[href*='/billing/payments/credit']"))
        )
        time.sleep(3)
        assert credit_button, "❌테스트 실패"
        print("✅테스트 성공!")

    # TC_002
    def test_profile_check(self, browser):
        login_page = login_Page(browser)
        login_page.login()
        time.sleep(3)

        credit_button = WebDriverWait(browser, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "[class*='MuiAvatar']"))
        )
        time.sleep(3)
        assert credit_button, "❌테스트 실패"
        print("✅테스트 성공!")

# class는 잘안하긴함
# Xpath 사용해라
# 요소 찾기 전 시간 넉넉히 주기
# 