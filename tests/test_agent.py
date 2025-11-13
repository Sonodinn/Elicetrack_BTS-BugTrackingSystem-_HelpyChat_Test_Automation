import pytest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import StaleElementReferenceException, TimeoutException, NoSuchElementException
from src.pages.login_page import LoginPage
from src.pages.main_page import MainPage
from src.pages.agent_page import AgentPage
from selenium.webdriver.common.action_chains import ActionChains

# TC_109: 에이전트 버튼 탐색
class TestAgentFind:
    def test_agent_find(self, driver_browser): 

        wait = WebDriverWait(driver_browser, 15)
        
        MAX_RETRIES = 3
        LOCATOR = (By.CSS_SELECTOR, 'a[href="/ai-helpy-chat/agent"]')
        
        for attempt in range(MAX_RETRIES):
            try:
                findagentButton = wait.until(EC.element_to_be_clickable(LOCATOR))
                findagentButton.click()
                print("✅ 테스트 성공: 에이전트 탐색 버튼 클릭 성공")
                break
                
            except StaleElementReferenceException:
                if attempt < MAX_RETRIES - 1:
                    print("⚠️ StaleElementReferenceException 발생")
                    time.sleep(1)
                    continue
                else:
                    raise
            except Exception as e:
                raise e 
            
        wait.until(EC.url_contains("/ai-helpy-chat/agent"))

# TC_110: 에이전트 검색 기능 테스트
class TestAgentSearch:
    def test_agent_search(self, driver_browser): 

        agent_page = AgentPage(driver_browser)
        wait = WebDriverWait(driver_browser, 15)

        try:
            agent_page.click_explore_agent_button()
        except Exception as e:
            pytest.fail("❌ 에이전트 버튼 탐색 실패")

        wait.until(EC.url_contains("/ai-helpy-chat/agent")) 

        SEARCH_INPUT_SELECTOR = 'input[placeholder="AI 에이전트 검색"]'
        search_box = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, SEARCH_INPUT_SELECTOR)))

        search_box.send_keys("나나")
        wait.until(EC.text_to_be_present_in_element_value((By.CSS_SELECTOR, SEARCH_INPUT_SELECTOR), "나나"))

        print("'나나' 입력 완료")

        NO_RESULT_LOCATOR = (By.CSS_SELECTOR, "h6.MuiTypography-subtitle1") 
        EXPECTED_NO_RESULT_TEXT = "검색 결과가 없습니다." 
        
        try:
            no_result_element = wait.until(
                EC.visibility_of_element_located(NO_RESULT_LOCATOR))
            print("✅ 테스트 성공: '나나' 검색 후 '결과 없음' 메시지 확인")
            assert EXPECTED_NO_RESULT_TEXT in no_result_element.text.strip(), \
                   "❌ 테스트 실패: 텍스트 출력이 안됨"

        except TimeoutException:
            assert False, "❌ 테스트 실패: 검색 결과 없음 메시지 요소가 15초 내에 표시되지 않음"
        except Exception:
            assert False, "❌ 테스트 실패: 검색 결과 없음 요소를 찾지 못함" 

        # 입력 내용 지우기(clear()를 안 쓴 이유 : 웹 환경에 따라 대기시간이 너무 증가하기 때문에)
        search_box = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, SEARCH_INPUT_SELECTOR)))
        search_box.send_keys(Keys.CONTROL + "a")
        search_box.send_keys(Keys.DELETE)
        wait.until(EC.text_to_be_present_in_element_value((By.CSS_SELECTOR, SEARCH_INPUT_SELECTOR), ""))
        print("🗑️ 입력 내용 삭제 완료")
        
        
        # 기존에 존재하는 에이전트 검색
        SEARCH_TERM_SUCCESS = "엘리스" 
        search_box.send_keys(SEARCH_TERM_SUCCESS)
        wait.until(EC.text_to_be_present_in_element_value((By.CSS_SELECTOR, SEARCH_INPUT_SELECTOR), SEARCH_TERM_SUCCESS))
        print("'엘리스' 입력 완료") 

        # 검색 결과 목록이 표시되는지 검증
        RESULT_TITLE_LOCATOR = (By.CSS_SELECTOR, ".MuiContainer-maxWidthLg .MuiGrid-container .MuiGrid-item p.MuiTypography-body1")
        try:
            wait.until(
            EC.text_to_be_present_in_element(RESULT_TITLE_LOCATOR, SEARCH_TERM_SUCCESS)
            )
        
            first_title_element = driver_browser.find_element(*RESULT_TITLE_LOCATOR)
            first_title_text = first_title_element.text.strip()
            
            # 3. Assertion: 검색어가 텍스트에 포함되어 있는지 확인
            assert SEARCH_TERM_SUCCESS in first_title_text, \
                f"❌ 테스트 실패: 검색 결과 제목에 '{SEARCH_TERM_SUCCESS}' 텍스트가 없음. 실제 텍스트: {first_title_text[:50]}..."
            
            print(f"✅ 테스트 성공: 결과 확인 성공! (제목: '{first_title_text}' 확인 완료)")
            
        except TimeoutException:
            pytest.fail(f"❌ 테스트 실패: '{SEARCH_TERM_SUCCESS}' 텍스트가 포함된 제목 요소가 15초 내에 표시되지 않음")
        except Exception as e:
            # 모든 예외를 다시 잡고, 어떤 오류 메시지인지 정확히 출력하도록 수정
            pytest.fail(f"❌ 테스트 실패: 검색 결과 제목 검증 중 오류 발생: {type(e).__name__} - {e}")

# TC_111: 에이전트 생성 기능 테스트
class TestAgentBuild:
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


# TC_112: 에이전트 미리보기 기능 테스트
class TestAgentPreview:
    def test_agent_preview(self, driver_browser): 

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

        NAME_LOCATOR = (By.NAME, "name")
        username_field = wait.until(EC.presence_of_element_located(NAME_LOCATOR))
        username_field.send_keys("여행가이드 봇")
        
        PREVIEW_TEXT_LOCATOR = (By.CSS_SELECTOR, 'h6.MuiTypography-h6')
        EXPECTED_TEXT = "여행가이드 봇"
        try:
            wait.until(
                EC.text_to_be_present_in_element(PREVIEW_TEXT_LOCATOR, EXPECTED_TEXT),
                message="❌ 테스트 실패: 미리보기에 반영되지 않음"
            )
            
            preview_element = driver_browser.find_element(*PREVIEW_TEXT_LOCATOR)

            assert preview_element.text == EXPECTED_TEXT, \
                "❌ 테스트 실패: 미리보기에 반영되지 않음"
            
            print("✅ 테스트 성공: 미리보기에 반영됨")
            
        except TimeoutException as e:
            assert False, "❌ 테스트 실패: 미리보기에 반영되지 않음"
      

# TC_113: 에이전트 공개설정 기능 테스트
class TestAgentPublicSetting:
    def test_agent_publicsetting(self, driver_browser): 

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
            assert False, f"❌ 테스트 실패: 만들기 버튼을 찾지 못함"


        # 3-1. 이름 (name) 입력
        NAME_LOCATOR = (By.NAME, "name")
        username_field = wait.until(EC.presence_of_element_located(NAME_LOCATOR))
        username_field.send_keys("가사로 노래찾기")
        print("✅ 이름 입력 완료")

        # 3-2. 설명 (description) 입력
        DESCRIPTION_LOCATOR = (By.CSS_SELECTOR, 'input[name="description"]')
        description_field = wait.until(EC.presence_of_element_located(DESCRIPTION_LOCATOR))
        description_field.send_keys("가사를 입력하면 해당 노래를 찾아주는 에이전트입니다.")
        print("✅ 설명 입력 완료")

        # 3-3. 시스템 프롬프트 (systemPrompt) 입력
        SYSTEM_PROMPT_LOCATOR = (By.CSS_SELECTOR, 'textarea[name="systemPrompt"]')
        systemPrompt_field = wait.until(EC.presence_of_element_located(SYSTEM_PROMPT_LOCATOR))
        systemPrompt_field.send_keys("가사를 입력하면 제목-가수이름을 출력, 정확하지 않은 가사여도 90% 비슷한 노래 가사를 찾아서 출력함")
        print("✅ 규칙 입력 완료")
        
        # 3-4. 시작 대화 (conversationStarters.0.value) 입력
        CONVERSATION_LOCATOR = (By.CSS_SELECTOR, 'input[name="conversationStarters.0.value"]')
        startConversation_field = wait.until(EC.presence_of_element_located(CONVERSATION_LOCATOR))
        startConversation_field.send_keys("가사를 입력하세요")
        print("✅ 시작 대화 입력 완료")
        
        
        # --- 4. 에이전트 만들기 버튼 클릭 (저장/게시 전) ---
        MAKE_BTN_LOCATOR = (By.CSS_SELECTOR, "button.MuiButton-containedPrimary")
        
        try:
            make_btn = wait.until(EC.element_to_be_clickable(MAKE_BTN_LOCATOR))
            make_btn.click()
            print("✅ '만들기' 버튼 클릭 완료")
        except TimeoutException:
            assert False, "❌ 테스트 실패: 만들기 버튼 클릭 불가."

        
        CLICK_ORGANIZATION_BTN_LOCATOR = (By.XPATH, "//label[.//p[text()='기관 내 공유']]")
        #XPATH로 한 이유 : 상위 요소로 묶여있기 때문에 하위 요소로 이동하는 CSS Selector를 사용 할 수 없음
        try:
            click_btn = wait.until(EC.element_to_be_clickable(CLICK_ORGANIZATION_BTN_LOCATOR))
            click_btn.click()
        except TimeoutException:
            assert False, "❌ 테스트 실패: 기관 내 공유 버튼 클릭 불가."


        CLICK_PUBLIC_BTN_LOCATOR = (By. XPATH, "//label[.//p[text()='나만 보기']]")

        try:
            click_btn = wait.until(EC.element_to_be_clickable(CLICK_PUBLIC_BTN_LOCATOR))
            click_btn.click()
        except TimeoutException:
            assert False, "❌ 테스트 실패: 나만 보기 버튼 클릭 불가."

# TC_114: 에이전트 오류 메세지 테스트
class TestAgentMessage:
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
        
# TC_115: 에이전트 조회 기능 테스트        
class TestAgentInquiry:
    def test_agent_inquiry(self, driver_browser): 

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

        NAME_LOCATOR = (By.NAME, "name")
        username_field = wait.until(EC.presence_of_element_located(NAME_LOCATOR))
        username_field.send_keys("가사로 노래찾기")
        print("✅ 이름 입력 완료")

        DESCRIPTION_LOCATOR = (By.CSS_SELECTOR, 'input[name="description"]')
        description_field = wait.until(EC.presence_of_element_located(DESCRIPTION_LOCATOR))
        description_field.send_keys("가사를 입력하면 해당 노래를 찾아주는 에이전트입니다.")
        print("✅ 설명 입력 완료")

        SYSTEM_PROMPT_LOCATOR = (By.CSS_SELECTOR, 'textarea[name="systemPrompt"]')
        systemPrompt_field = wait.until(EC.presence_of_element_located(SYSTEM_PROMPT_LOCATOR))
        systemPrompt_field.send_keys("가사를 입력하면 제목-가수이름을 출력, 정확하지 않은 가사여도 90% 비슷한 노래 가사를 찾아서 출력함")
        print("✅ 규칙 입력 완료")

        CONVERSATION_LOCATOR = (By.CSS_SELECTOR, 'input[name="conversationStarters.0.value"]')
        startConversation_field = wait.until(EC.presence_of_element_located(CONVERSATION_LOCATOR))
        startConversation_field.send_keys("가사를 입력하세요")
        print("✅ 시작 대화 입력 완료")
        
        MAKE_BTN_LOCATOR = (By.CSS_SELECTOR, "button.MuiButton-containedPrimary")
        
        try:
            make_btn = wait.until(EC.element_to_be_clickable(MAKE_BTN_LOCATOR))
            make_btn.click()
            print("✅ 테스트 성공: '만들기' 버튼 클릭 완료")
        except TimeoutException:
            assert False, "❌ 테스트 실패: 만들기 버튼을 찾지 못함"

        
        SAVE_BTN_LOCATOR = (By.CSS_SELECTOR, 'button[form="publish-setting-form"]')
        
        try:
            save_btn = wait.until(EC.element_to_be_clickable(SAVE_BTN_LOCATOR))
            save_btn.click()
            print("✅ 테스트 성공: 최종 '저장/게시' 버튼 클릭 완료")
        except TimeoutException:
            assert False, "❌ 테스트 실패: 최종 저장 버튼을 찾지 못함"


        print("✅ 에이전트 생성 완료 및 테스트 종료")

        CHAT_START_BUTTON_LOCATOR = (By.XPATH, "//button[text()='채팅 시작하기']")
        try:
            chat_button = wait.until(
                EC.element_to_be_clickable(CHAT_START_BUTTON_LOCATOR)
            )

            chat_button.click()
            print("✅ '채팅 시작하기' 버튼 클릭 성공")

        except TimeoutException:
            print(f"❌ 테스트 실패: '채팅 시작하기' 버튼을 찾지 못함.")
            assert False, "채팅 시작하기 버튼 타임아웃" 
       
# TC_116: 에이전트 수정 기능 테스트
class TestAgentModify:
    def test_agent_modify(self, driver_browser):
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

        driver_browser.back()       
        agent_page = AgentPage(driver_browser)
        wait = WebDriverWait(driver_browser, 15)

        SCROLL_CONTAINER_LOCATOR = (By.CSS_SELECTOR, '.MuiGrid-container.virtuoso-grid-list')
        wait = WebDriverWait(driver_browser, 10)

        try:
            # 1. 스크롤 컨테이너 요소를 찾습니다.
            scroll_container_element = wait.until(
                EC.presence_of_element_located(SCROLL_CONTAINER_LOCATOR)
            )
            
            # 2. JavaScript를 사용하여 컨테이너를 중간 위치로 스크롤합니다.
            # scrollHeight / 2 는 컨테이너의 전체 높이의 절반을 의미합니다.
            driver_browser.execute_script(
                """
                var container = arguments[0];
                container.scrollTop = container.scrollHeight / 2;
                """,
                scroll_container_element # 첫 번째 인자 (arguments[0])로 컨테이너를 전달
            )
            
            print("✅ 스크롤 컨테이너를 중간 위치로 스크롤 완료")

        except TimeoutException:
            pytest.fail("❌ 스크롤 컨테이너를 찾지 못하여 스크롤 실패.")
        print("✅ 스크롤 후 새로운 요소가 화면에 나타났음을 확인했습니다. 스크롤 성공!")
       
#-------------------------------------------------------------------------------------------------------------
        AGENT_CARD_LOCATOR = (By.XPATH, "//a[.//p[contains(., '가사로 노래찾기')]]")
        agent_card_element = wait.until(EC.visibility_of_element_located(AGENT_CARD_LOCATOR))
        actions = ActionChains(driver_browser)
        actions.move_to_element(agent_card_element).perform()

        HAMBURGER_LOCATOR_RELATIVE = (By.XPATH, ".//button[@aria-label='menu']")
        hamburger_button = agent_card_element.find_element(*HAMBURGER_LOCATOR_RELATIVE)
        wait.until(EC.element_to_be_clickable(hamburger_button))
        hamburger_button.click()

        EDIT_BUTTON_LOCATOR = (By.XPATH, "//li[contains(., '편집')]")
        edit_button = wait.until(EC.element_to_be_clickable(EDIT_BUTTON_LOCATOR))
        wait.until(EC.element_to_be_clickable(edit_button))
        edit_button.click()

#TC-117 : 에이전트 수정 후 업데이트 확인
        NAME_LOCATOR = (By.NAME, "name")
        username_field = wait.until(EC.presence_of_element_located(NAME_LOCATOR))
        username_field.send_keys(Keys.CONTROL+"a")
        username_field.send_keys(Keys.DELETE)
        username_field.send_keys("노래찾기")

        UPDATE_BTN_LOCATOR = (By.CSS_SELECTOR, "button.MuiButton-containedPrimary")
        try:
            make_btn = wait.until(EC.element_to_be_clickable(UPDATE_BTN_LOCATOR))
            make_btn.click()
            print("✅ '만들기' 버튼 클릭 완료")
        except TimeoutException:
            assert False, "❌ 테스트 실패: '만들기' 버튼을 못찾음"

        SAVE_BTN_LOCATOR = (By.CSS_SELECTOR, 'button[form="publish-setting-form"]')       
        try:
            save_btn = wait.until(EC.element_to_be_clickable(SAVE_BTN_LOCATOR))
            save_btn.click()
            print("✅ 최종 '저장/게시' 버튼 클릭 완료")
        except TimeoutException:
            assert False, "❌ 테스트 실패: '저장/개시' 버튼을 못찾음"
            
# TC_118: 에이전트 삭제 기능 테스트
class TestAgentDelete:
    def test_agent_delete(self, driver_browser): 
        agent_page = AgentPage(driver_browser)
        wait = WebDriverWait(driver_browser, 15)

        try:
            agent_page.click_explore_agent_button()
        except Exception as e:
            pytest.fail("❌ 에이전트 버튼 탐색 실패")
            
        wait.until(EC.url_contains("/ai-helpy-chat/agent")) 

        SCROLL_CONTAINER_LOCATOR = (By.CSS_SELECTOR, '.MuiGrid-container.virtuoso-grid-list')
        wait = WebDriverWait(driver_browser, 10)

        try:
            # 1. 스크롤 컨테이너 요소를 찾습니다.
            scroll_container_element = wait.until(
                EC.presence_of_element_located(SCROLL_CONTAINER_LOCATOR)
            )
            
            # 2. JavaScript를 사용하여 컨테이너를 중간 위치로 스크롤합니다.
            # scrollHeight / 2 는 컨테이너의 전체 높이의 절반을 의미합니다.
            driver_browser.execute_script(
                """
                var container = arguments[0];
                container.scrollTop = container.scrollHeight / 2;
                """,
                scroll_container_element # 첫 번째 인자 (arguments[0])로 컨테이너를 전달
            )
            
            print("✅ 스크롤 컨테이너를 중간 위치로 스크롤 완료")

        except TimeoutException:
            pytest.fail("❌ 스크롤 컨테이너를 찾지 못하여 스크롤 실패.")
        print("✅ 스크롤 후 새로운 요소가 화면에 나타났음을 확인했습니다. 스크롤 성공!")
        
        AGENT_CARD_LOCATOR = (By.XPATH, "//a[.//p[text()='가사로 노래찾기']]")

        agent_page = AgentPage(driver_browser)
        wait = WebDriverWait(driver_browser, 15)
        agent_card_element = wait.until(EC.visibility_of_element_located(AGENT_CARD_LOCATOR))
        
        actions = ActionChains(driver_browser)
        actions.move_to_element(agent_card_element).perform()

        HAMBURGER_LOCATOR_RELATIVE = (By.XPATH, ".//button[@aria-label='menu']")

        hamburger_button = agent_card_element.find_element(*HAMBURGER_LOCATOR_RELATIVE)
        wait.until(EC.element_to_be_clickable(hamburger_button))
        hamburger_button.click()

        EDIT_BUTTON_LOCATOR = (By.XPATH, "//li[contains(., '삭제')]")
        edit_button = wait.until(EC.element_to_be_clickable(EDIT_BUTTON_LOCATOR))
        wait.until(EC.element_to_be_clickable(edit_button))
        edit_button.click()

#TC-118 : 에이전트 삭제 취소 버튼 작동 테스트

        CANCEL_BUTTON_LOCATOR = (By. XPATH, "//button[text()='취소']")
        try:
            # 취소 버튼이 화면에 나타날 때까지 대기 (모달이 떴는지 확인)
            cancel_button = wait.until(EC.visibility_of_element_located(CANCEL_BUTTON_LOCATOR))
            wait.until(EC.element_to_be_clickable(cancel_button))
            cancel_button.click()
            print("✅ '취소' 버튼 클릭 성공")
        except TimeoutException:
            assert False, "❌ 테스트 실패: 삭제 확인 모달의 '취소' 버튼을 찾지 못함"
            
        wait.until(EC.invisibility_of_element_located(CANCEL_BUTTON_LOCATOR))
        print("✅ 테스트 성공: 삭제 모달이 사라져 취소가 성공적으로 완료")
        
        time.sleep(1)

#TC-119 : 에이전트 삭제 완료 테스트

        hamburger_button.click()
        try:
            delete_menu_button_reopen = wait.until(EC.element_to_be_clickable(EDIT_BUTTON_LOCATOR))
            delete_menu_button_reopen.click()
            print("✅ 테스트 성공 : '삭제' 메뉴 재클릭")
        except TimeoutException:
             assert False, "❌ 테스트 실패: 재진입 시 드롭다운 메뉴에서 '삭제' 버튼을 찾지 못함."


        FINAL_DELETE_BUTTON_LOCATOR = (By. XPATH, "//button[text()='삭제']")
        try:
            delete_button = wait.until(EC.visibility_of_element_located(FINAL_DELETE_BUTTON_LOCATOR))
            wait.until(EC.element_to_be_clickable(delete_button))
            delete_button.click()
            print("✅ 테스트 성공: 최종 '삭제' 버튼 클릭 성공")
        except TimeoutException:
            assert False, "❌ 테스트 실패: 삭제 확인 모달의 최종 '삭제' 버튼을 찾지 못함"

# TC_120: 내 에이전트 기능테스트
class TestAgentMyAgent:
    def test_agent_myagent(self, driver_browser): 

        agent_page = AgentPage(driver_browser)
        wait = WebDriverWait(driver_browser, 15)

        try:
            agent_page.click_explore_agent_button()
        except Exception as e:
            pytest.fail("❌ 에이전트 버튼 탐색 실패")

        wait.until(EC.url_contains("/ai-helpy-chat/agent")) 

        MY_AGENT_LOCATOR = (By.XPATH, "//a[text()='내 에이전트']")
        try:
            my_agent_button = wait.until(EC.element_to_be_clickable(MY_AGENT_LOCATOR))
            my_agent_button.click()
            print("✅ '내 에이전트' 페이지 이동 완료")
        except TimeoutException:
            assert False, "❌ 테스트 실패: '내 에이전트' 버튼을 찾을 수 없음"

        LIST_CONTAINER_LOCATOR = (By.CSS_SELECTOR, "div.MuiContainer-root.MuiContainer-maxWidthLg.css-irgchr")
        try:
            list_container = wait.until(EC.visibility_of_all_elements_located(LIST_CONTAINER_LOCATOR))
            print("✅ 테스트 성공: '목록 컨테이너가 정상적으로 출력")
        except TimeoutException:
            assert False, "❌ 테스트 실패: 목록 컨테이너가 출력 되지 않음"

        AGENT_CARD_LOCATOR = (By.CSS_SELECTOR, "a.MuiCard-root")

        try:
            first_agent_card = wait.until(EC.visibility_of_element_located(AGENT_CARD_LOCATOR))
            print("✅ 첫 번째 에이전트 카드 찾기 성공.")
        except TimeoutException:
             assert False, "❌ 테스트 실패: 목록에 표시할 에이전트 카드가 없음"

        try:
            first_agent_card = wait.until(EC.visibility_of_element_located(AGENT_CARD_LOCATOR))
            print("✅ 첫 번째 에이전트 카드 찾기 성공.")
        except TimeoutException:
             assert False, "❌ 테스트 실패: 목록에 표시할 에이전트 카드가 없음"
        
#TC-121 : 출력된 에이전트 별 제목, 공개범위, 편집 아이콘, 삭제 아이콘 확인     
        try:
             first_agent_card.find_element(By.CSS_SELECTOR, "p.MuiTypography-body1") 
             first_agent_card.find_element(By.CSS_SELECTOR, "span.MuiTypography-caption") 
             print("✅ 테스트 성공: 에이전트 제목 및 공개범위 텍스트 출력 확인")
        except NoSuchElementException:
             assert False, "❌ 테스트 실패: 에이전트 제목 또는 공개범위 텍스트 요소를 찾지 못함"
        
        AGENT_CARD_LOCATOR = (By.CSS_SELECTOR, "a.MuiCard-root")
        try:
            first_agent_card = wait.until(EC.visibility_of_element_located(AGENT_CARD_LOCATOR))
            print("✅ 첫 번째 에이전트 카드 갱신 성공.")
        except TimeoutException:
            assert False, "❌ 테스트 실패: 목록에 표시할 에이전트 카드가 없음"
        
        PEN_BUTTON_XPATH = "./div[3]/button[1]"
        TRASH_BUTTON_XPATH = "./div[3]/button[2]"

        try:
            pen_icon_element = first_agent_card.find_element(By.XPATH, PEN_BUTTON_XPATH)
            wait.until(EC.visibility_of(pen_icon_element))
            print("✅ 테스트 성공: 펜 아이콘이 정상적으로 출력됨")
        except (NoSuchElementException, TimeoutException):
            assert False, "❌ 테스트 실패: 펜 아이콘이 출력되지 않거나 카드 내에서 찾을 수 없음"
        try:
            trash_icon_element = first_agent_card.find_element(By.XPATH, TRASH_BUTTON_XPATH)
            wait.until(EC.visibility_of(trash_icon_element))
            print("✅ 테스트 성공: 휴지통 아이콘이 정상적으로 출력됨")
        except (NoSuchElementException, TimeoutException):
            assert False, "❌ 테스트 실패: 휴지통 아이콘이 출력되지 않거나 카드 내에서 찾을 수 없음"
            
        print("✅ 테스트 성공")

#TC-122 : 편집 아이콘 버튼 클릭

        try:
            pen_icon_element = first_agent_card.find_element(By.XPATH, PEN_BUTTON_XPATH)
            wait.until(EC.element_to_be_clickable(pen_icon_element))
            pen_icon_element.click()
            print("✅ 테스트 성공: 펜 아이콘이 정상적으로 클릭됨")
        except (NoSuchElementException, TimeoutException):
            assert False, "❌ 테스트 실패: 펜 아이콘이 클릭 되지 않음"

# TC_123: 내 에이전트 삭제테스트
class TestAgentMyAgentDelete:
    def test_agent_myagent_delete(self, driver_browser): 

        agent_page = AgentPage(driver_browser)
        wait = WebDriverWait(driver_browser, 15)

        try:
            agent_page.click_explore_agent_button()
        except Exception as e:
            pytest.fail("❌ 에이전트 버튼 탐색 실패")

        wait.until(EC.url_contains("/ai-helpy-chat/agent")) 

        MY_AGENT_LOCATOR = (By.XPATH, "//a[text()='내 에이전트']")
        try:
            my_agent_button = wait.until(EC.element_to_be_clickable(MY_AGENT_LOCATOR))
            my_agent_button.click()
            print("✅ '내 에이전트' 페이지 이동 완료")
        except TimeoutException:
            assert False, "❌ 테스트 실패: '내 에이전트' 버튼을 찾을 수 없음"

        LIST_CONTAINER_LOCATOR = (By.CSS_SELECTOR, "div.MuiContainer-root.MuiContainer-maxWidthLg.css-irgchr")
        try:
            list_container = wait.until(EC.visibility_of_all_elements_located(LIST_CONTAINER_LOCATOR))
            print("✅ 테스트 성공: '목록 컨테이너가 정상적으로 출력")
        except TimeoutException:
            assert False, "❌ 테스트 실패: 목록 컨테이너가 출력 되지 않음"

        AGENT_CARD_LOCATOR = (By.CSS_SELECTOR, "a.MuiCard-root")

        try:
            first_agent_card = wait.until(EC.visibility_of_element_located(AGENT_CARD_LOCATOR))
            print("✅ 첫 번째 에이전트 카드 찾기 성공.")
        except TimeoutException:
             assert False, "❌ 테스트 실패: 목록에 표시할 에이전트 카드가 없음"

        try:
            first_agent_card = wait.until(EC.visibility_of_element_located(AGENT_CARD_LOCATOR))
            print("✅ 첫 번째 에이전트 카드 찾기 성공.")
        except TimeoutException:
             assert False, "❌ 테스트 실패: 목록에 표시할 에이전트 카드가 없음"

        TRASH_BUTTON_XPATH = "./div[3]/button[2]"

        try:
            trash_icon_element = first_agent_card.find_element(By.XPATH, TRASH_BUTTON_XPATH)
            wait.until(EC.element_to_be_clickable(trash_icon_element))
            trash_icon_element.click()
            print("✅ 테스트 성공: 휴지통 아이콘이 정상적으로 클릭됨")
        except (NoSuchElementException, TimeoutException):
            assert False, "❌ 테스트 실패: 휴지통 아이콘이 클릭 되지 않음"
        
        FINAL_DELETE_BUTTON_LOCATOR = (By. XPATH, "//button[text()='삭제']")
        try:
            delete_button = wait.until(EC.visibility_of_element_located(FINAL_DELETE_BUTTON_LOCATOR))
            wait.until(EC.element_to_be_clickable(delete_button))
            delete_button.click()
            print("✅ 테스트 성공: 최종 '삭제' 버튼 클릭 성공")
        except TimeoutException:
            assert False, "❌ 테스트 실패: 삭제 확인 모달의 최종 '삭제' 버튼을 찾지 못함"