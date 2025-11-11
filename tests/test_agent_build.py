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
from src.pages.agent_page import AgentPage

class TestagentBuild:
    # TC_111: 에이전트 생성 기능 테스트
    def test_agent_build(self, driver_browser): 
        agent_page = AgentPage(driver_browser)
        wait = WebDriverWait(driver_browser, 15)

        try:
            agent_page.click_explore_agent_button()
        except Exception as e:
            pytest.fail("❌ 에이전트 버튼 탐색 실패")
            
        wait.until(EC.url_contains("/ai-helpy-chat/agent")) 

        BUILD_LOCATOR = (By.CSS_SELECTOR, 'a[href="/ai-helpy-chat/agent/builder"]')
        try:
            buildButton = wait.until(EC.element_to_be_clickable(BUILD_LOCATOR))
            buildButton.click()
            print("✅ 만들기 버튼 클릭 완료")
        except TimeoutException as e:
            assert False, "❌ 테스트 실패: 만들기 버튼을 찾지 못함"


        # 이름 (name) 입력
        NAME_LOCATOR = (By.NAME, "name")
        username_field = wait.until(EC.presence_of_element_located(NAME_LOCATOR))
        username_field.send_keys("가사로 노래찾기")
        print("✅ 이름 입력 완료: '가사로 노래찾기'")

        # 설명 (description) 입력
        DESCRIPTION_LOCATOR = (By.CSS_SELECTOR, 'input[name="description"]')
        description_field = wait.until(EC.presence_of_element_located(DESCRIPTION_LOCATOR))
        description_field.send_keys("가사를 입력하면 해당 노래를 찾아주는 에이전트입니다.")
        print("✅ 설명 입력 완료")

        # 시스템 프롬프트 입력
        SYSTEM_PROMPT_LOCATOR = (By.CSS_SELECTOR, 'textarea[name="systemPrompt"]')
        systemPrompt_field = wait.until(EC.presence_of_element_located(SYSTEM_PROMPT_LOCATOR))
        systemPrompt_field.send_keys("가사를 입력하면 제목-가수이름을 출력, 정확하지 않은 가사여도 90% 비슷한 노래 가사를 찾아서 출력함")
        print("✅ 규칙(System Prompt) 입력 완료")
        
        # 시작 대화 입력
        CONVERSATION_LOCATOR = (By.CSS_SELECTOR, 'input[name="conversationStarters.0.value"]')
        startConversation_field = wait.until(EC.presence_of_element_located(CONVERSATION_LOCATOR))
        startConversation_field.send_keys("가사를 입력하세요")
        print("✅ 시작 대화 입력 완료")
        
        
        MAKE_BTN_LOCATOR = (By.CSS_SELECTOR, "button.MuiButton-containedPrimary")
        
        try:
            make_btn = wait.until(EC.element_to_be_clickable(MAKE_BTN_LOCATOR))
            make_btn.click()
            print("✅ '만들기' 버튼 클릭 완료")
        except TimeoutException:
            assert False, "❌ 테스트 실패: 만들기 버튼을 찾지 못함"

        
        SAVE_BTN_LOCATOR = (By.CSS_SELECTOR, 'button[form="publish-setting-form"]')
        
        try:
            save_btn = wait.until(EC.element_to_be_clickable(SAVE_BTN_LOCATOR))
            save_btn.click()
            print("✅ 최종 '저장/게시' 버튼 클릭 완료")
        except TimeoutException:
            assert False, "❌ 테스트 실패: 최종 저장 버튼을 찾지 못함"


        print("✅ 에이전트 생성 완료 및 테스트 종료")

        # 🚨 테스트 완료 후 브라우저 창 닫힘 방지
        time.sleep(5)