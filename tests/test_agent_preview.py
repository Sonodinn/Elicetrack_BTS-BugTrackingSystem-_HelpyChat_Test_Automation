import pytest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import StaleElementReferenceException, TimeoutException
from src.pages.login_page import LoginPage # 사용자 모듈 임포트 유지

class TestagentPreview:
    # TC_111: 에이전트 미리보기 기능 테스트
    def test_agent_preview(self, driver): 

        WAIT_TIMEOUT = 15
        wait = WebDriverWait(driver, WAIT_TIMEOUT)
        
        # --- 1. 에이전트 탐색 페이지로 이동 (Stale Element 재시도) ---
        print("➡️ 에이전트 탐색 버튼 클릭 시도...")
        
        MAX_RETRIES = 3
        EXPLORE_LOCATOR = (By.CSS_SELECTOR, 'a[href="/ai-helpy-chat/agent"]')
        
        for attempt in range(MAX_RETRIES):
            try:
                exploreButton = wait.until(EC.element_to_be_clickable(EXPLORE_LOCATOR))
                exploreButton.click()
                print(f"✅ 에이전트 탐색 버튼 클릭 성공 (시도: {attempt + 1})")
                break
            except StaleElementReferenceException:
                if attempt < MAX_RETRIES - 1:
                    print(f"⚠️ StaleElementReferenceException 발생. 재시도... ({attempt + 1}/{MAX_RETRIES})")
                    time.sleep(1)
                    continue
                else:
                    raise
            except Exception as e:
                raise e 
            
        # 페이지 이동 대기
        wait.until(EC.url_contains("/ai-helpy-chat/agent")) 
        print("✅ 에이전트 탐색 페이지 이동 완료")

        # --- 2. 만들기 (Build) 버튼 클릭 ---
        print("➡️ 만들기 버튼 클릭 시도...")
        BUILD_LOCATOR = (By.CSS_SELECTOR, 'a[href="/ai-helpy-chat/agent/builder"]')
        try:
            buildButton = wait.until(EC.element_to_be_clickable(BUILD_LOCATOR))
            buildButton.click()
            print("✅ 만들기 버튼 클릭 완료")
        except TimeoutException as e:
            assert False, f"❌ 테스트 실패: 만들기 버튼({BUILD_LOCATOR})을 {WAIT_TIMEOUT}초 내에 찾지 못했습니다."

        NAME_LOCATOR = (By.NAME, "name")
        username_field = wait.until(EC.presence_of_element_located(NAME_LOCATOR))
        username_field.send_keys("여행가이드 봇")
        
        PREVIEW_TEXT_LOCATOR = (By.CSS_SELECTOR, 'h6.MuiTypography-h6')
        EXPECTED_TEXT = "여행가이드 봇"
        try:
            # 미리보기 요소에 텍스트가 반영될 때까지 대기
            wait.until(
                EC.text_to_be_present_in_element(PREVIEW_TEXT_LOCATOR, EXPECTED_TEXT),
                message="❌ 미리보기에 반영되지 않았습니다."
            )
            
            preview_element = driver.find_element(*PREVIEW_TEXT_LOCATOR)

            assert preview_element.text == EXPECTED_TEXT, \
                "❌ 미리보기에 반영되지 않았습니다."
            
            print("✅ 한글 입력 반영 성공!")
            
        except TimeoutException as e:
            assert False, "❌ 미리보기에 반영되지 않았습니다."

        time.sleep(5)       