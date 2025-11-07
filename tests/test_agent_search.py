import pytest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
# 🚨 StaleElementReferenceException 처리를 위해 임포트합니다.
from selenium.common.exceptions import StaleElementReferenceException 
from src.pages.login_page import LoginPage

class Testagentsearch:
    # TC_106: 에이전트 검색 기능 테스트
    def test_agent_search(self, driver): 

        wait = WebDriverWait(driver, 15)
        
        # 에이전트 탐색 버튼 클릭
        print("➡️ 에이전트 탐색 버튼 클릭 시도...")
        
        MAX_RETRIES = 3
        LOCATOR = (By.CSS_SELECTOR, 'a[href="/ai-helpy-chat/agent"]')
        
        for attempt in range(MAX_RETRIES):
            try:
                # 1-1. 버튼 찾기 (클릭 가능할 때까지 기다림)
                findagentButton = wait.until(
                    EC.element_to_be_clickable(LOCATOR)
                )
                
                # 1-2. 클릭 시도
                findagentButton.click()
                print(f"✅ 에이전트 탐색 버튼 클릭 성공 (시도: {attempt + 1})")
                
                # 클릭 성공했으므로 루프 탈출
                break
                
            except StaleElementReferenceException:
                # Stale 오류 발생 시, 재시도 (마지막 시도 제외)
                if attempt < MAX_RETRIES - 1:
                    print("⚠️ StaleElementReferenceException 발생")
                    time.sleep(1) # 짧은 대기 후 재시도
                    continue
                else:
                    # 최종 시도에서도 실패하면 예외 발생
                    raise # StaleElementReferenceException 발생
            
        # 페이지 이동 대기
        wait.until(EC.url_contains("/ai-helpy-chat/agent")) 

        #  검색 상자 찾기
        print("🔍 검색 상자 찾기...")
        SEARCH_INPUT_SELECTOR = "input.MuiInputBase-input"
        search_box = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, SEARCH_INPUT_SELECTOR))
        )

        # 검색 상자에 텍스트 입력
        search_box.send_keys("나나")
        print("    > '나나' 입력 완료")
        time.sleep(1) 
        
        # 검색 결과 없음 검증 (CSS 선택자 기반)
        NO_RESULT_LOCATOR = (By.CSS_SELECTOR, "h6.MuiTypography-subtitle1") 
        EXPECTED_NO_RESULT_TEXT = "No search results found." 
        
        try:
            no_result_element = wait.until(
                EC.visibility_of_element_located(NO_RESULT_LOCATOR) 
            )
            
            assert EXPECTED_NO_RESULT_TEXT in no_result_element.text.strip(), \
                   f"❌ 테스트 실패: 예상된 '{EXPECTED_NO_RESULT_TEXT}' 대신 '{no_result_element.text.strip()}'가 표시됨"
            
            print("✅ '나나' 검색 후 '결과 없음' 메시지 확인 성공!")
            
        except Exception as e:
            print(f"❌ 시나리오 1 FAIL: 검색 결과 없음 메시지 요소를 찾지 못함 (오류: {e.__class__.__name__})")
            assert False, "❌ 테스트 실패: 15초 내에 검색 결과 없음 요소를 찾지 못함" 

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
            
            result_list = driver.find_elements(*RESULT_ITEM_LOCATOR)
            
            assert len(result_list) > 0, "❌ 테스트 실패: 검색어 입력 후 검색 결과 아이템을 찾지 못했습니다."
            
            print(f"✅ 시나리오 2 PASS: '{SEARCH_TERM_SUCCESS}' 검색 후 {len(result_list)}개의 결과 확인 성공!")
            
        except Exception as e:
            print(f"❌ 시나리오 2 FAIL: 검색 결과 목록 요소를 찾지 못함 (오류: {e.__class__.__name__})")
            assert False, "❌ 테스트 실패: 검색 결과 목록을 15초 내에 찾지 못함"