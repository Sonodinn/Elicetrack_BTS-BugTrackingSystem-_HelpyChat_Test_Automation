import pytest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import StaleElementReferenceException 
from src.pages.login_page import LoginPage
from src.pages.main_page import MainPage

class Testagentsearch:
    # TC_110: 에이전트 검색 기능 테스트
    def test_agent_search(self, driver_browser): 

        wait = WebDriverWait(driver_browser, 15)
        
        print("➡️ 에이전트 탐색 버튼 클릭 시도")
        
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
                    print("⚠️ StaleElementReferenceException 발생")
                    time.sleep(1)
                    continue
                else:
                    raise 
            
        wait.until(EC.url_contains("/ai-helpy-chat/agent")) 

        print("🔍 검색 상자 찾기...")
        SEARCH_INPUT_SELECTOR = "input.MuiInputBase-input"
        search_box = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, SEARCH_INPUT_SELECTOR))
        )

        # 검색 상자에 텍스트 입력
        search_box.send_keys("나나")
        print("'나나' 입력 완료")
        time.sleep(1) 
        
        # 검색 결과 없음 검증 (CSS 선택자 기반)
        NO_RESULT_LOCATOR = (By.CSS_SELECTOR, "h6.MuiTypography-subtitle1") 
        EXPECTED_NO_RESULT_TEXT = "검색 결과가 없습니다." 
        
        try:
            no_result_element = wait.until(
                EC.visibility_of_element_located(NO_RESULT_LOCATOR) 
            )
            
            assert EXPECTED_NO_RESULT_TEXT in no_result_element.text.strip(), \
                   "❌ 테스트 실패: 텍스트 출력이 안됨"
            
            print("✅ 테스트 성공: '나나' 검색 후 '결과 없음' 메시지 확인")
            
        except Exception as e:
            print("❌ 테스트 실패: 검색 결과 없음 메시지 요소를 찾지 못함")
            assert False, "❌ 테스트 실패: 검색 결과 없음 요소를 찾지 못함" 

        # 입력 내용 지우기(clear()를 안 쓴 이유 : 웹 환경에 따라 대기시간이 너무 증가하기 때문에)
        search_box.send_keys(Keys.CONTROL + "a")
        search_box.send_keys(Keys.DELETE)
        print("🗑️ 입력 내용 삭제 완료")
        time.sleep(1) 
        
        # 기존에 존재하는 에이전트 검색
        SEARCH_TERM_SUCCESS = "엘리스" 
        search_box.send_keys(SEARCH_TERM_SUCCESS)
        print("'엘리스' 입력 완료")
        time.sleep(1) 

        # 검색 결과 목록이 표시되는지 검증
        RESULT_ITEM_LOCATOR = (By.CSS_SELECTOR, ".MuiGrid-item") 
        
        try:
            wait.until(
                EC.visibility_of_element_located(RESULT_ITEM_LOCATOR)
            )
            
            result_list = driver_browser.find_elements(*RESULT_ITEM_LOCATOR)
            
            assert len(result_list) > 0, "❌ 테스트 실패: 검색어 입력 후 검색 결과 아이템을 찾지 못함"
            
            print("✅ 테스트 성공: 결과 확인 성공!")
            
        except Exception as e:
            print("❌ 테스트 실패: 검색 결과 목록 요소를 찾지 못함")
            assert False, "❌ 테스트 실패: 검색 결과 목록을 찾지 못함"