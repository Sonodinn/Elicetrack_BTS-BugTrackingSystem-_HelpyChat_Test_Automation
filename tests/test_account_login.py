import pytest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from src.pages.login_page import login_Page
# 테스트페이지: https://qatrack.elice.io/ai-helpy-chat


# TC_001
def test_credit_check(browser):
    login_page = login_Page(browser)
    email_locator = login_Page(browser).email_Input  
    browser.get("https://qatrack.elice.io/ai-helpy-chat")
    time.sleep(3)

    WebDriverWait(browser, 10).until(
        EC.visibility_of_element_located(email_locator)
    )

    login_page.login("srgr25@naver.com", "qa11223344@")
    credit_button = WebDriverWait(browser, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "a[href*='/billing/payments/credit']"))
    )
    assert credit_button, "❌테스트 실패"
    print("✅테스트 성공!")

# TC_002
def test_profile_check(browser):
    login_page = login_Page(browser)
    email_locator = login_Page(browser).email_Input
    browser.get("https://qatrack.elice.io/ai-helpy-chat")
    time.sleep(3)

    WebDriverWait(browser, 10).until(
        EC.visibility_of_element_located(email_locator)
    )
    login_page.login("srgr25@naver.com", "qa11223344@")
    credit_button = WebDriverWait(browser, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "[class*='MuiAvatar']"))
    )
    assert credit_button, "❌테스트 실패"
    print("✅테스트 성공!")
