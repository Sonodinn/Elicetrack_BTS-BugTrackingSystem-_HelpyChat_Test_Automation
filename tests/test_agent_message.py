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

class TestagentMessage:
    # TC_114: 에이전트 오류 메세지 테스트
    def test_agent_message(self, driver_browser): 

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
            print("✅ 테스트 성공: 만들기 버튼 클릭 완료")
        except TimeoutException as e:
            assert False, "❌ 테스트 실패: 만들기 버튼을 찾지 못함"

        DESCRIPTION_LOCATOR = (By.CSS_SELECTOR, 'input[name="description"]')
        description_field = wait.until(EC.presence_of_element_located(DESCRIPTION_LOCATOR))
        description_field.send_keys("가사를 입력하면 해당 노래를 찾아주는 에이전트입니다.")
        print("✅ 설명 입력 완료")

        ERROR_NAME_MESSAGE_LOCATOR = (By. XPATH, "//p[text()='이름을 입력해주세요']")
        expected_text = "이름을 입력해주세요"
        
        print("➡️ 경고 메시지 출력 확인 시도")
        try:
            error_message_element = wait.until(
                EC.visibility_of_element_located(ERROR_NAME_MESSAGE_LOCATOR)
            )
            
            actual_text = error_message_element.text.strip()
            
            assert actual_text == expected_text, \
                "❌ 경고 텍스트 불일치"
                
            print("✅ 테스트 성공: 경고 메시지가 정상적으로 출력됨.")
            
        except TimeoutException:
            assert False, "❌ 테스트 실패: 경고 메시지를 찾지 못함"
        except Exception as e:
            raise e
        
        ERROR_SYSTEMPROMPT_MESSAGE_LOCATOR = (By. XPATH, "//p[text()='규칙을 입력해주세요']")

        expected_text_rule = "규칙을 입력해주세요"

        print("➡️ 경고 메시지 출력 확인 시도")
        try:
            error_message_element = wait.until(
                EC.visibility_of_element_located(ERROR_SYSTEMPROMPT_MESSAGE_LOCATOR)
            )
            
            actual_text = error_message_element.text.strip()
            
            assert actual_text == expected_text_rule, \
                "❌ 경고 텍스트 불일치"
                
            print("✅ 테스트 성공: 경고 메시지가 정상적으로 출력됨")
        
        except TimeoutException:
            assert False, "❌ 테스트 실패: 경고 메시지를 찾지 못함"
        except Exception as e:
            raise e