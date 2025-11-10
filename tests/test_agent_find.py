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

class TestagentFind:
    # TC_109: 에이전트 버튼 탐색
    def test_agent_find(self, driver_browser): 

        wait = WebDriverWait(driver_browser, 15)
        
        print("➡️ 에이전트 탐색 버튼 클릭 시도...")
        
        MAX_RETRIES = 3
        LOCATOR = (By.CSS_SELECTOR, 'a[href="/ai-helpy-chat/agent"]')
        
        for attempt in range(MAX_RETRIES):
            try:
                findagentButton = wait.until(
                    EC.element_to_be_clickable(LOCATOR)
                )
                findagentButton.click()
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
                # TimeoutException 등 다른 예외가 발생하면 바로 종료
                raise e 
            
        # 페이지 이동 대기
        wait.until(EC.url_contains("/ai-helpy-chat/agent")) 

