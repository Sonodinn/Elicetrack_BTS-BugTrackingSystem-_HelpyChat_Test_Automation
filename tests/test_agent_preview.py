import pytest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import StaleElementReferenceException, TimeoutException
from src.pages.login_page import LoginPage 
from src.pages.main_page import MainPage

class TestagentPreview:
    # TC_112: 에이전트 미리보기 기능 테스트
    def test_agent_preview(self, driver_browser): 

        WAIT_TIMEOUT = 15
        wait = WebDriverWait(driver_browser, WAIT_TIMEOUT)
        
        print("➡️ 에이전트 탐색 버튼 클릭 시도")
        
        MAX_RETRIES = 3
        EXPLORE_LOCATOR = (By.CSS_SELECTOR, 'a[href="/ai-helpy-chat/agent"]')
        
        for attempt in range(MAX_RETRIES):
            try:
                exploreButton = wait.until(EC.element_to_be_clickable(EXPLORE_LOCATOR))
                exploreButton.click()
                print("✅ 에이전트 탐색 버튼 클릭 성공")
                break
            except StaleElementReferenceException:
                if attempt < MAX_RETRIES - 1:
                    print("⚠️ StaleElementReferenceException 발생")
                    time.sleep(1)
                    continue
                else:
                    raise
            except Exception as e:
                raise e 
            
        
        wait.until(EC.url_contains("/ai-helpy-chat/agent")) 
        print("✅ 에이전트 탐색 페이지 이동 완료")

        
        print("➡️ 만들기 버튼 클릭 시도")
        BUILD_LOCATOR = (By.CSS_SELECTOR, 'a[href="/ai-helpy-chat/agent/builder"]')
        try:
            buildButton = wait.until(EC.element_to_be_clickable(BUILD_LOCATOR))
            buildButton.click()
            print("✅ 만들기 버튼 클릭 완료")
        except TimeoutException as e:
            assert False, "❌ 테스트 실패: 만들기 버튼을 찾지 못함"

        NAME_LOCATOR = (By.NAME, "name")
        username_field = wait.until(EC.presence_of_element_located(NAME_LOCATOR))
        username_field.send_keys("여행가이드 봇")
        
        PREVIEW_TEXT_LOCATOR = (By.CSS_SELECTOR, 'h6.MuiTypography-h6')
        EXPECTED_TEXT = "여행가이드 봇"
        try:
            wait.until(
                EC.text_to_be_present_in_element(PREVIEW_TEXT_LOCATOR, EXPECTED_TEXT),
                message="❌ 테스트 실패: 미리보기에 반영되지 않음"
            )
            
            preview_element = driver_browser.find_element(*PREVIEW_TEXT_LOCATOR)

            assert preview_element.text == EXPECTED_TEXT, \
                "❌ 테스트 실패: 미리보기에 반영되지 않음"
            
            print("✅ 테스트 성공: 미리보기에 반영됨")
            
        except TimeoutException as e:
            assert False, "❌ 테스트 실패: 미리보기에 반영되지 않음"

        time.sleep(5)       