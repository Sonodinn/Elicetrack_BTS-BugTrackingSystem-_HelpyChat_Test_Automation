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

class TestagentBuild:
    # TC_111: 에이전트 생성 기능 테스트
    def test_agent_build(self, driver_browser): 

        WAIT_TIMEOUT = 15
        wait = WebDriverWait(driver_browser, WAIT_TIMEOUT)
        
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


        # 3-1. 이름 (name) 입력
        NAME_LOCATOR = (By.NAME, "name")
        username_field = wait.until(EC.presence_of_element_located(NAME_LOCATOR))
        username_field.send_keys("가사로 노래찾기")
        print("✅ 이름 입력 완료: '가사로 노래찾기'")

        # 3-2. 설명 (description) 입력
        DESCRIPTION_LOCATOR = (By.CSS_SELECTOR, 'input[name="description"]')
        description_field = wait.until(EC.presence_of_element_located(DESCRIPTION_LOCATOR))
        description_field.send_keys("가사를 입력하면 해당 노래를 찾아주는 에이전트입니다.")
        print("✅ 설명 입력 완료")

        # 3-3. 시스템 프롬프트 (systemPrompt) 입력
        SYSTEM_PROMPT_LOCATOR = (By.CSS_SELECTOR, 'textarea[name="systemPrompt"]')
        systemPrompt_field = wait.until(EC.presence_of_element_located(SYSTEM_PROMPT_LOCATOR))
        systemPrompt_field.send_keys("가사를 입력하면 제목-가수이름을 출력, 정확하지 않은 가사여도 90% 비슷한 노래 가사를 찾아서 출력함")
        print("✅ 규칙(System Prompt) 입력 완료")
        
        # 3-4. 시작 대화 (conversationStarters.0.value) 입력
        CONVERSATION_LOCATOR = (By.CSS_SELECTOR, 'input[name="conversationStarters.0.value"]')
        startConversation_field = wait.until(EC.presence_of_element_located(CONVERSATION_LOCATOR))
        startConversation_field.send_keys("가사를 입력하세요")
        print("✅ 시작 대화 입력 완료")
        
        
        # --- 4. 에이전트 만들기 버튼 클릭 (저장/게시 전) ---
        print("➡️ 에이전트 '만들기' 버튼 클릭 시도...")
        MAKE_BTN_LOCATOR = (By.CSS_SELECTOR, "button.MuiButton-containedPrimary")
        
        try:
            make_btn = wait.until(EC.element_to_be_clickable(MAKE_BTN_LOCATOR))
            make_btn.click()
            print("✅ '만들기' 버튼 클릭 완료")
        except TimeoutException:
            assert False, f"❌ 테스트 실패: 만들기 버튼({MAKE_BTN_LOCATOR})을 {WAIT_TIMEOUT}초 내에 찾지 못했습니다."

        # --- 5. 최종 저장/게시 버튼 클릭 ---
        # 만들기 버튼 클릭 후 페이지가 바뀌거나, 팝업이 뜰 수 있으므로 다음 요소 대기
        
        print("➡️ 최종 '저장/게시' 버튼 클릭 시도...")
        SAVE_BTN_LOCATOR = (By.CSS_SELECTOR, 'button[form="publish-setting-form"]')
        
        try:
            save_btn = wait.until(EC.element_to_be_clickable(SAVE_BTN_LOCATOR))
            save_btn.click()
            print("✅ 최종 '저장/게시' 버튼 클릭 완료")
        except TimeoutException:
            assert False, f"❌ 테스트 실패: 최종 저장 버튼({SAVE_BTN_LOCATOR})을 {WAIT_TIMEOUT}초 내에 찾지 못했습니다."

        # --- 6. 에이전트 생성 확인 (선택 사항: 성공 메시지 또는 URL 이동) ---
        # 성공 메시지 또는 에이전트 목록 페이지로 이동하는지 확인하는 로직을 추가할 수 있습니다.
        # 예: wait.until(EC.url_contains("/ai-helpy-chat/agent/detail"))

        print("✅ 에이전트 생성 완료 및 테스트 종료")

        # 🚨 테스트 완료 후 브라우저 창 닫힘 방지
        time.sleep(5)