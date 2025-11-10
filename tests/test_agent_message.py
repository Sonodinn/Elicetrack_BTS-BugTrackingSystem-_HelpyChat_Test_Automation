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

class TestagentMessage:
    # TC_114: 에이전트 오류 메세지 테스트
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

        DESCRIPTION_LOCATOR = (By.CSS_SELECTOR, 'input[name="description"]')
        description_field = wait.until(EC.presence_of_element_located(DESCRIPTION_LOCATOR))
        description_field.send_keys("가사를 입력하면 해당 노래를 찾아주는 에이전트입니다.")
        print("✅ 설명 입력 완료")

        ERROR_NAME_MESSAGE_LOCATOR = (By. XPATH, "//p[text()='이름을 입력해주세요']")
        expected_text = "이름을 입력해주세요"
        
        print(f"➡️ 경고 메시지 '{expected_text}' 출력 확인 시도...")
        try:
            # 메시지 요소가 화면에 나타날 때까지 대기
            error_message_element = wait.until(
                EC.visibility_of_element_located(ERROR_NAME_MESSAGE_LOCATOR)
            )
            
            # 메시지 텍스트 검증
            actual_text = error_message_element.text.strip()
            
            # 텍스트가 예상과 정확히 일치하는지 최종 확인
            assert actual_text == expected_text, \
                f"❌ 경고 텍스트 불일치: 예상 '{expected_text}', 실제 '{actual_text}'"
                
            print(f"✅ 테스트 성공: 경고 메시지 '{expected_text}'가 정상적으로 출력됨.")
            
        except TimeoutException:
            assert False, f"❌ 테스트 실패: '{expected_text}' 경고 메시지를 {WAIT_TIMEOUT}초 내에 찾지 못했습니다."
        except Exception as e:
            raise e
        
        ERROR_SYSTEMPROMPT_MESSAGE_LOCATOR = (By. XPATH, "//p[text()='규칙을 입력해주세요']")

        expected_text_rule = "규칙을 입력해주세요"

        print(f"➡️ 경고 메시지 '{expected_text_rule}' 출력 확인 시도...")
        try:
            # 메시지 요소가 화면에 나타날 때까지 대기
            error_message_element = wait.until(
                EC.visibility_of_element_located(ERROR_SYSTEMPROMPT_MESSAGE_LOCATOR)
            )
            
            # 메시지 텍스트 검증
            actual_text = error_message_element.text.strip()
            
            # 텍스트가 예상과 정확히 일치하는지 최종 확인
            assert actual_text == expected_text_rule, \
                f"❌ 경고 텍스트 불일치: 예상 '{expected_text_rule}', 실제 '{actual_text}'"
                
            print(f"✅ 테스트 성공: 경고 메시지 '{expected_text_rule}'가 정상적으로 출력됨.")
        
        except TimeoutException:
            assert False, f"❌ 테스트 실패: '{expected_text_rule}' 경고 메시지를 {WAIT_TIMEOUT}초 내에 찾지 못했습니다."
        except Exception as e:
            raise e