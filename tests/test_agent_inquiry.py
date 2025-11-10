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

class TestagentInquiry:
    # TC_114: 에이전트 조회 기능 테스트
    def test_agent_build(self, driver_browser): 

        WAIT_TIMEOUT = 15
        wait = WebDriverWait(driver_browser, WAIT_TIMEOUT)
        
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
            
        wait.until(EC.url_contains("/ai-helpy-chat/agent")) 
        print("✅ 에이전트 탐색 페이지 이동 완료")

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
        username_field.send_keys("가사로 노래찾기")
        print("✅ 이름 입력 완료: '가사로 노래찾기'")

        DESCRIPTION_LOCATOR = (By.CSS_SELECTOR, 'input[name="description"]')
        description_field = wait.until(EC.presence_of_element_located(DESCRIPTION_LOCATOR))
        description_field.send_keys("가사를 입력하면 해당 노래를 찾아주는 에이전트입니다.")
        print("✅ 설명 입력 완료")

        SYSTEM_PROMPT_LOCATOR = (By.CSS_SELECTOR, 'textarea[name="systemPrompt"]')
        systemPrompt_field = wait.until(EC.presence_of_element_located(SYSTEM_PROMPT_LOCATOR))
        systemPrompt_field.send_keys("가사를 입력하면 제목-가수이름을 출력, 정확하지 않은 가사여도 90% 비슷한 노래 가사를 찾아서 출력함")
        print("✅ 규칙(System Prompt) 입력 완료")

        CONVERSATION_LOCATOR = (By.CSS_SELECTOR, 'input[name="conversationStarters.0.value"]')
        startConversation_field = wait.until(EC.presence_of_element_located(CONVERSATION_LOCATOR))
        startConversation_field.send_keys("가사를 입력하세요")
        print("✅ 시작 대화 입력 완료")
        
        
        print("➡️ 에이전트 '만들기' 버튼 클릭 시도...")
        MAKE_BTN_LOCATOR = (By.CSS_SELECTOR, "button.MuiButton-containedPrimary")
        
        try:
            make_btn = wait.until(EC.element_to_be_clickable(MAKE_BTN_LOCATOR))
            make_btn.click()
            print("✅ '만들기' 버튼 클릭 완료")
        except TimeoutException:
            assert False, f"❌ 테스트 실패: 만들기 버튼({MAKE_BTN_LOCATOR})을 {WAIT_TIMEOUT}초 내에 찾지 못했습니다."

        
        print("➡️ 최종 '저장/게시' 버튼 클릭 시도...")
        SAVE_BTN_LOCATOR = (By.CSS_SELECTOR, 'button[form="publish-setting-form"]')
        
        try:
            save_btn = wait.until(EC.element_to_be_clickable(SAVE_BTN_LOCATOR))
            save_btn.click()
            print("✅ 최종 '저장/게시' 버튼 클릭 완료")
        except TimeoutException:
            assert False, f"❌ 테스트 실패: 최종 저장 버튼({SAVE_BTN_LOCATOR})을 {WAIT_TIMEOUT}초 내에 찾지 못했습니다."


        print("✅ 에이전트 생성 완료 및 테스트 종료")

        driver_browser.back() 
        print("✅ 브라우저 '뒤로가기' 실행")

        print("➡️ '뒤로가기' 후 목록 페이지 복귀 확인 시도...")
        wait.until(EC.url_contains("/ai-helpy-chat/agent"))

        AGENT_CARD_LOCATOR = (By.XPATH, f"//a[.//p[text()='{'가사로 노래찾기'}']]")

        print(f"➡️ 생성된 에이전트 카드 '{'가사로 노래찾기'}'가 목록에 있는지 확인 시도...")
        
        try:
            agent_card_element = wait.until(
                EC.visibility_of_element_located(AGENT_CARD_LOCATOR)
            )
            
            assert agent_card_element.is_displayed()
            print(f"✅ 에이전트 카드 '{'가사로 노래찾기'}' 목록에서 정상적으로 발견됨.")
            
            time.sleep(5)

            agent_card_element.click()
            print("✅ 에이전트 카드 클릭 성공")
            
            wait.until(EC.url_matches(r"/ai-helpy-chat/agent/[0-9a-fA-F-]{36}$"))
            print("✅ 에이전트 상세 페이지로 정상 이동 확인")

        except TimeoutException:
            assert False, f"❌ 테스트 실패: 에이전트 '{'가사로 노래찾기'}' 카드를 {WAIT_TIMEOUT}초 내에 찾지 못했거나 상세 페이지로 이동하지 못했습니다."
        except Exception as e:
            raise e
            
        print("🎉 모든 테스트 단계 성공적으로 완료.")
        
        time.sleep(5)        
