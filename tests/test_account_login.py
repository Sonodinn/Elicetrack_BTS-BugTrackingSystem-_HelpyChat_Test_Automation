import pytest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from src.pages.login_page import LoginPage
from src.pages.main_page import MainPage
from src.utils import locator
# 테스트페이지: https://qatrack.elice.io/ai-helpy-chat



class TestAccountFunctions:
    # TC_001
    def test_credit_check(self, driver_browser):
        credit_button = WebDriverWait(driver_browser, 10).until(
            EC.presence_of_element_located(locator.CREDIT_BTN_KR)
        )
        assert credit_button, "❌테스트 실패"
        print("✅테스트 성공!")

    # TC_002
    def test_profile_check(self, driver_browser):
        check_profile = WebDriverWait(driver_browser, 10).until(
            EC.presence_of_element_located(locator.PROFILE_BTN)
        )
        assert check_profile, "❌테스트 실패"
        print("✅테스트 성공!")
    # TC_003
    def test_language_change_kr(self, driver_browser):
        changed_lang_kr = WebDriverWait(driver_browser, 10).until(
            EC.text_to_be_present_in_element(locator.CREDIT_BTN_KR, "크레딧")
        )
        WebDriverWait(driver_browser, 10).until(
            EC.element_to_be_clickable(locator.PROFILE_BTN)
        ).click()
        
        WebDriverWait(driver_browser, 10).until(
            EC.element_to_be_clickable(locator.LANGUAGES_BTN)
        ).click()
        
        WebDriverWait(driver_browser, 10).until(
            EC.element_to_be_clickable(locator.LANGUAGES_KR)
        ).click()
        
        changed_lang_kr = WebDriverWait(driver_browser, 10).until(
            EC.text_to_be_present_in_element(locator.CREDIT_BTN_KR, "크레딧")
        )

        assert changed_lang_kr, "언어 설정 실패"
        
        # WebDriverWait(driver, 10).until(
        #     EC.element_to_be_clickable(By.XPATH")
        # ).click()

   

# class는 잘안하긴함
# Xpath 사용해라
# 요소 찾기 전 시간 넉넉히 주기