import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, StaleElementReferenceException
from src.utils import locator

class AgentPage:

    EXPLORE_LOCATOR = (By.CSS_SELECTOR, 'a[href="/ai-helpy-chat/agent"]')
    MAX_RETRIES = 3
    WAIT_TIMEOUT = 15

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, self.WAIT_TIMEOUT)

    def click_explore_agent_button(self):       
        print("➡️ AgentPage 객체를 사용하여 에이전트 탐색 버튼 클릭 시도")
        
        for attempt in range(self.MAX_RETRIES):
            try:
                exploreButton = self.wait.until(EC.element_to_be_clickable(self.EXPLORE_LOCATOR))
                exploreButton.click()
                print("✅ 에이전트 탐색 버튼 클릭 성공")
                
                self.wait.until(EC.url_contains("/ai-helpy-chat/agent"))
                print("✅ 페이지 이동 완료 확인")
                return True 
                
            except StaleElementReferenceException:
                if attempt < self.MAX_RETRIES - 1:
                    print("⚠️ StaleElementReferenceException 발생")
                    time.sleep(1)
                    continue
                else:
                    raise
            except Exception as e:
                print(f"❌ 버튼 클릭 또는 페이지 이동 중 예상치 못한 오류 발생: {e}")
                raise

    def navigate_to_builder(self):
        """'만들기' 버튼을 클릭하여 에이전트 빌더 페이지로 이동합니다."""
        try:
            buildButton = self.wait.until(EC.element_to_be_clickable(locator.BUILD_LOCATOR))
            buildButton.click()
            print("✅ 만들기 버튼 클릭 완료")
        except TimeoutException:
            raise AssertionError("❌ '만들기' 버튼을 찾지 못함")
        
    def enter_agent_details(self, name: str, description: str, system_prompt: str, start_conversation: str):
        
        name_field = self.wait.until(EC.element_to_be_clickable(locator.NAME_LOCATOR))
        name_field.send_keys(name)
        print(f"✅ 이름 입력 완료: '{name}'")

        description_field = self.wait.until(EC.element_to_be_clickable(locator.DESCRIPTION_LOCATOR))
        description_field.send_keys(description)
        print("✅ 설명 입력 완료")

        system_prompt_field = self.wait.until(EC.element_to_be_clickable(locator.SYSTEM_PROMPT_LOCATOR))
        system_prompt_field.send_keys(system_prompt)
        print("✅ 규칙(System Prompt) 입력 완료")

        start_conversation_field = self.wait.until(EC.element_to_be_clickable(locator.CONVERSATION_LOCATOR))
        start_conversation_field.send_keys(start_conversation)
        print("✅ 시작 대화 입력 완료")

    def save_and_publish_agent(self):
        try:
            make_btn = self.wait.until(EC.element_to_be_clickable(locator.MAKE_BTN_LOCATOR))
            make_btn.click()
            print("✅ 폼 제출 '만들기' 버튼 클릭 완료")
        except TimeoutException:
            raise AssertionError("❌ 폼 제출용 '만들기' 버튼을 찾지 못함")
        
        try:
            org_btn = self.wait.until(EC.element_to_be_clickable(locator.CLICK_ORGANIZATION_BTN_LOCATOR))
            org_btn.click()
            print("✅ 기관내 공유 버튼 클릭 완료")
        except TimeoutException:
            raise AssertionError("❌ 기관내 공유 버튼을 찾지 못함")    
        
        try:
            save_btn = self.wait.until(EC.element_to_be_clickable(locator.SAVE_BTN_LOCATOR))
            save_btn.click()
            print("✅ 최종 '저장/게시' 버튼 클릭 완료")
        except TimeoutException:
            raise AssertionError("❌ 최종 저장 버튼을 찾지 못함")