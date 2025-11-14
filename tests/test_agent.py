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
from src.utils import locator

# TC_109: 에이전트 버튼 탐색
class TestAgent:
    def test_agent_find(self, driver_browser): 

        wait = WebDriverWait(driver_browser, 15)
        
        MAX_RETRIES = 3
        
        for attempt in range(MAX_RETRIES):
            try:
                findagentButton = wait.until(EC.element_to_be_clickable(locator.FIND_AGENT_BUTTON_LOCATOR))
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
    def test_agent_search(self, driver_browser): 

        wait = WebDriverWait(driver_browser, 15)

        search_box = wait.until(EC.element_to_be_clickable(locator.SEARCH_INPUT_SELECTOR))

        search_box.send_keys("나나")
        wait.until(EC.text_to_be_present_in_element_value(locator.SEARCH_INPUT_SELECTOR, "나나"))

        print("'나나' 입력 완료")

        EXPECTED_NO_RESULT_TEXT = "검색 결과가 없습니다." 
        
        try:
            no_result_element = wait.until(
                EC.visibility_of_element_located(locator.NO_RESULT_LOCATOR))
            print("✅ 테스트 성공: '나나' 검색 후 '결과 없음' 메시지 확인")
            assert EXPECTED_NO_RESULT_TEXT in no_result_element.text.strip(), \
                   "❌ 테스트 실패: 텍스트 출력이 안됨"

        except TimeoutException:
            assert False, "❌ 테스트 실패: 검색 결과 없음 메시지 요소가 15초 내에 표시되지 않음"
        except Exception:
            assert False, "❌ 테스트 실패: 검색 결과 없음 요소를 찾지 못함" 

        # 입력 내용 지우기(clear()를 안 쓴 이유 : 웹 환경에 따라 대기시간이 너무 증가하기 때문에)
        search_box = wait.until(EC.element_to_be_clickable(locator.SEARCH_INPUT_SELECTOR))
        search_box.send_keys(Keys.CONTROL + "a")
        search_box.send_keys(Keys.DELETE)
        wait.until(EC.text_to_be_present_in_element_value(locator.SEARCH_INPUT_SELECTOR, ""))
        print("🗑️ 입력 내용 삭제 완료")
        
        
        # 기존에 존재하는 에이전트 검색
        SEARCH_TERM_SUCCESS = "엘리스" 
        search_box.send_keys(SEARCH_TERM_SUCCESS)
        wait.until(EC.text_to_be_present_in_element_value(locator.SEARCH_INPUT_SELECTOR, SEARCH_TERM_SUCCESS))
        print("'엘리스' 입력 완료") 

        # 검색 결과 목록이 표시되는지 검증
        try:
            wait.until(
            EC.text_to_be_present_in_element(locator.RESULT_TITLE_LOCATOR, SEARCH_TERM_SUCCESS)
            )
        
            first_title_element = driver_browser.find_element(*locator.RESULT_TITLE_LOCATOR)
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

        search_box = wait.until(EC.element_to_be_clickable(locator.SEARCH_INPUT_SELECTOR))
        search_box.send_keys(Keys.CONTROL + "a")
        search_box.send_keys(Keys.DELETE)
        wait.until(EC.text_to_be_present_in_element_value(locator.SEARCH_INPUT_SELECTOR, ""))
        print("🗑️ 입력 내용 삭제 완료")

        time.sleep(2)
            
# TC_111: 에이전트 생성 기능 테스트
    def test_agent_build(self, driver_browser):

        agent_page = AgentPage(driver_browser)
        wait = WebDriverWait(driver_browser, 15)

        wait.until(EC.url_contains("/ai-helpy-chat/agent")) 

        try:
            buildButton = wait.until(EC.element_to_be_clickable(locator.BUILD_LOCATOR))
            buildButton.click()
            print("✅ 만들기 버튼 클릭 완료")
        except TimeoutException as e:
            assert False, "❌ 테스트 실패: 만들기 버튼을 찾지 못함"
        
        try:
            agent_page.navigate_to_builder()
        except AssertionError as e:
            pytest.fail(f"{e}") 
        
        agent_page.enter_agent_details(
            name="가사로 노래찾기",
            description="가사를 입력하면 해당 노래를 찾아주는 에이전트입니다.",
            system_prompt="가사를 입력하면 제목-가수이름을 출력, 정확하지 않은 가사여도 90% 비슷한 노래 가사를 찾아서 출력함",
            start_conversation="가사를 입력하세요"
        )
        
        try:
            agent_page.save_and_publish_agent()
        except AssertionError as e:
            pytest.fail(f"{e}")

        print("✅ 에이전트 생성 완료 및 테스트 종료")


# TC_112: 에이전트 미리보기 기능 테스트
    def test_agent_preview(self, driver_browser): 

        driver_browser.back()

        agent_page = AgentPage(driver_browser)
        wait = WebDriverWait(driver_browser, 15)

        wait.until(EC.url_contains("/ai-helpy-chat/agent")) 

        try:
            buildButton = wait.until(EC.element_to_be_clickable(locator.BUILD_LOCATOR))
            buildButton.click()
            print("✅ 만들기 버튼 클릭 완료")
        except TimeoutException as e:
            assert False, "❌ 테스트 실패: 만들기 버튼을 찾지 못함"

        username_field = wait.until(EC.presence_of_element_located(locator.NAME_LOCATOR))
        username_field.send_keys("여행가이드 봇")
        
        EXPECTED_TEXT = "여행가이드 봇"
        try:
            wait.until(
                EC.text_to_be_present_in_element(locator.PREVIEW_TEXT_LOCATOR, EXPECTED_TEXT),
                message="❌ 테스트 실패: 미리보기에 반영되지 않음"
            )
            
            preview_element = driver_browser.find_element(*locator.PREVIEW_TEXT_LOCATOR)

            assert preview_element.text == EXPECTED_TEXT, \
                "❌ 테스트 실패: 미리보기에 반영되지 않음"
            
            print("✅ 테스트 성공: 미리보기에 반영됨")
            
        except TimeoutException as e:
            assert False, "❌ 테스트 실패: 미리보기에 반영되지 않음"
      

# TC_113: 에이전트 공개설정 기능 테스트
    def test_agent_publicsetting(self, driver_browser): 
        
        driver_browser.back()

        agent_page = AgentPage(driver_browser)
        wait = WebDriverWait(driver_browser, 15)

        wait.until(EC.url_contains("/ai-helpy-chat/agent")) 
        
        try:
            buildButton = wait.until(EC.element_to_be_clickable(locator.BUILD_LOCATOR))
            buildButton.click()
            print("✅ 만들기 버튼 클릭 완료")
        except TimeoutException as e:
            assert False, f"❌ 테스트 실패: 만들기 버튼을 찾지 못함"

        username_field = wait.until(EC.presence_of_element_located(locator.NAME_LOCATOR))
        username_field.send_keys("가사로 노래찾기")
        print("✅ 이름 입력 완료")

        description_field = wait.until(EC.presence_of_element_located(locator.DESCRIPTION_LOCATOR))
        description_field.send_keys("가사를 입력하면 해당 노래를 찾아주는 에이전트입니다.")
        print("✅ 설명 입력 완료")

        systemPrompt_field = wait.until(EC.presence_of_element_located(locator.SYSTEM_PROMPT_LOCATOR))
        systemPrompt_field.send_keys("가사를 입력하면 제목-가수이름을 출력, 정확하지 않은 가사여도 90% 비슷한 노래 가사를 찾아서 출력함")
        print("✅ 규칙 입력 완료")
        
        startConversation_field = wait.until(EC.presence_of_element_located(locator.CONVERSATION_LOCATOR))
        startConversation_field.send_keys("가사를 입력하세요")
        print("✅ 시작 대화 입력 완료")
        
        try:
            make_btn = wait.until(EC.element_to_be_clickable(locator.MAKE_BTN_LOCATOR))
            make_btn.click()
            print("✅ '만들기' 버튼 클릭 완료")
        except TimeoutException:
            assert False, "❌ 테스트 실패: 만들기 버튼 클릭 불가."

        #XPATH로 한 이유 : 상위 요소로 묶여있기 때문에 하위 요소로 이동하는 CSS Selector를 사용 할 수 없음
        try:
            click_btn = wait.until(EC.element_to_be_clickable(locator.CLICK_ORGANIZATION_BTN_LOCATOR))
            click_btn.click()
        except TimeoutException:
            assert False, "❌ 테스트 실패: 기관 내 공유 버튼 클릭 불가."

        try:
            click_btn = wait.until(EC.element_to_be_clickable(locator.CLICK_PUBLIC_BTN_LOCATOR))
            click_btn.click()
        except TimeoutException:
            assert False, "❌ 테스트 실패: 나만 보기 버튼 클릭 불가."
        
        try:
            save_btn = wait.until(EC.element_to_be_clickable(locator.SAVE_BTN_LOCATOR))
            save_btn.click()
            print("✅ 최종 '저장/게시' 버튼 클릭 완료")
        except TimeoutException:
            assert False, "❌ 테스트 실패: 최종 저장 버튼을 찾지 못함"

        print("✅ 에이전트 생성 완료 및 테스트 종료")

# TC_114: 에이전트 오류 메세지 테스트
    def test_agent_message(self, driver_browser): 

        driver_browser.back()
        agent_page = AgentPage(driver_browser)
        wait = WebDriverWait(driver_browser, 15)

        wait.until(EC.url_contains("/ai-helpy-chat/agent")) 

        try:
            buildButton = wait.until(EC.element_to_be_clickable(locator.BUILD_LOCATOR))
            buildButton.click()
            print("✅ 테스트 성공: 만들기 버튼 클릭 완료")
        except TimeoutException as e:
            assert False, "❌ 테스트 실패: 만들기 버튼을 찾지 못함"

        description_field = wait.until(EC.presence_of_element_located(locator.DESCRIPTION_LOCATOR))
        description_field.send_keys("가사를 입력하면 해당 노래를 찾아주는 에이전트입니다.")
        print("✅ 설명 입력 완료")

        expected_text = "이름을 입력해주세요"
        
        try:
            error_message_element = wait.until(
                EC.visibility_of_element_located(locator.ERROR_NAME_MESSAGE_LOCATOR)
            )
            
            actual_text = error_message_element.text.strip()
            
            assert actual_text == expected_text, \
                "❌ 경고 텍스트 불일치"
                
            print("✅ 테스트 성공: 경고 메시지가 정상적으로 출력됨.")
            
        except TimeoutException:
            assert False, "❌ 테스트 실패: 경고 메시지를 찾지 못함"
        except Exception as e:
            raise e

        expected_text_rule = "규칙을 입력해주세요"

        try:
            error_message_element = wait.until(
                EC.visibility_of_element_located(locator.ERROR_SYSTEMPROMPT_MESSAGE_LOCATOR))
            
            actual_text = error_message_element.text.strip()
            
            assert actual_text == expected_text_rule, \
                "❌ 경고 텍스트 불일치"
                
            print("✅ 테스트 성공: 경고 메시지가 정상적으로 출력됨")
        
        except TimeoutException:
            assert False, "❌ 테스트 실패: 경고 메시지를 찾지 못함"
        except Exception as e:
            raise e
        
# TC_115: 에이전트 조회 기능 테스트        
    def test_agent_inquiry(self, driver_browser): 
        driver_browser.back()

        agent_page = AgentPage(driver_browser)
        wait = WebDriverWait(driver_browser, 15)

        wait.until(EC.url_contains("/ai-helpy-chat/agent")) 

        try:
            buildButton = wait.until(EC.element_to_be_clickable(locator.BUILD_LOCATOR))
            buildButton.click()
            print("✅ 테스트 성공: 만들기 버튼 클릭 완료")
        except TimeoutException as e:
            assert False, "❌ 테스트 실패: 만들기 버튼을 찾지 못함"
        
        agent_page.enter_agent_details(
            name="가사로 노래찾기",
            description="가사를 입력하면 해당 노래를 찾아주는 에이전트입니다.",
            system_prompt="가사를 입력하면 제목-가수이름을 출력, 정확하지 않은 가사여도 90% 비슷한 노래 가사를 찾아서 출력함",
            start_conversation="가사를 입력하세요"
        )
        
        try:
            agent_page.save_and_publish_agent()
        except AssertionError as e:
            pytest.fail(f"{e}")

        print("✅ 에이전트 생성 완료 및 테스트 종료")

        try:
            chat_button = wait.until(
                EC.element_to_be_clickable(locator.CHAT_START_BUTTON_LOCATOR))

            chat_button.click()
            print("✅ '채팅 시작하기' 버튼 클릭 성공")

        except TimeoutException:
            print(f"❌ 테스트 실패: '채팅 시작하기' 버튼을 찾지 못함.")
            assert False, "채팅 시작하기 버튼 타임아웃" 
       
# TC_116: 에이전트 수정 기능 테스트
    def test_agent_modify(self, driver_browser):

        agent_page = AgentPage(driver_browser)
        wait = WebDriverWait(driver_browser, 15)

        try:
            agent_page.click_explore_agent_button()
        except Exception as e:
            pytest.fail("❌ 에이전트 버튼 탐색 실패")
        wait.until(EC.url_contains("/ai-helpy-chat/agent"))
        
        try:
            WebDriverWait(driver_browser, 10).until(
                EC.presence_of_element_located(locator.RIGHT_CONTENT_CONTAINER))
            print("✅ 오른쪽 콘텐츠 메인 텍스트 로딩 확인.")
        except TimeoutException:
            pytest.fail("❌ 오른쪽 콘텐츠 메인 텍스트(로더)를 30초 내에 찾지 못했습니다.")

        try:
            scroll_elements = wait.until(
                EC.presence_of_all_elements_located(locator.ALL_SCROLL_CONTAINERS_LOCATOR))
            
            if len(scroll_elements) > 1:
                scroll_container_element = scroll_elements[1] 
                print("✅ 확인된 인덱스(1)를 사용하여 오른쪽 스크롤 요소를 선택했습니다.")
            else:
                pytest.fail(f"❌ 스크롤 컨테이너 요소가 2개 이상이 아닙니다. 현재 개수: {len(scroll_elements)}개")
            
            driver_browser.execute_script("arguments[0].focus();", scroll_container_element)
            
            last_height = -1 
            scroll_count = 0

            print("🔎 무한 스크롤을 시작합니다.")
            
            while True:
                current_height = driver_browser.execute_script(
                    "return arguments[0].scrollHeight", 
                    scroll_container_element
                )
                
                if current_height == last_height:
                    print(f"✅ 스크롤 끝에 도달했습니다. 총 {scroll_count}회 스크롤했습니다.")
                    break
                    
                driver_browser.execute_script(
                    "arguments[0].scrollTop = arguments[0].scrollHeight", 
                    scroll_container_element
                )
                
                time.sleep(1.5) 
                
                last_height = current_height
                scroll_count += 1
                
        except TimeoutException:
            pytest.fail("❌ 스크롤 컨테이너를 찾지 못하여 스크롤 실패. (타임아웃)")
        except Exception as e:
            pytest.fail(f"❌ 스크롤 중 예상치 못한 예외 발생: {e}")
       
        agent_card_element = wait.until(EC.visibility_of_element_located(locator.AGENT_CARD_LOCATOR))
        actions = ActionChains(driver_browser)
        actions.move_to_element(agent_card_element).perform()

        hamburger_button = agent_card_element.find_element(*locator.HAMBURGER_LOCATOR_RELATIVE)
        wait.until(EC.element_to_be_clickable(hamburger_button))
        hamburger_button.click()

        edit_button = wait.until(EC.element_to_be_clickable(locator.EDIT_BUTTON_LOCATOR))
        wait.until(EC.element_to_be_clickable(edit_button))
        edit_button.click()

#TC-117 : 에이전트 수정 후 업데이트 확인

        username_field = wait.until(EC.presence_of_element_located(locator.NAME_LOCATOR))
        username_field.send_keys(Keys.CONTROL+"a")
        username_field.send_keys(Keys.DELETE)
        username_field.send_keys("노래찾기")

        try:
            make_btn = wait.until(EC.element_to_be_clickable(locator.UPDATE_BTN_LOCATOR))
            make_btn.click()
            print("✅ '만들기' 버튼 클릭 완료")
        except TimeoutException:
            assert False, "❌ 테스트 실패: '만들기' 버튼을 못찾음"
      
        try:
            save_btn = wait.until(EC.element_to_be_clickable(locator.SAVE_BTN_LOCATOR))
            save_btn.click()
            print("✅ 최종 '저장/게시' 버튼 클릭 완료")
        except TimeoutException:
            assert False, "❌ 테스트 실패: '저장/개시' 버튼을 못찾음"
            
# TC_118: 에이전트 삭제 기능 테스트
    def test_agent_delete(self, driver_browser): 
        driver_browser.back()
        agent_page = AgentPage(driver_browser)
        wait = WebDriverWait(driver_browser, 15)
            
        wait.until(EC.url_contains("/ai-helpy-chat/agent")) 
        
        try:
            WebDriverWait(driver_browser, 10).until(
                EC.presence_of_element_located(locator.RIGHT_CONTENT_CONTAINER))
            print("✅ 오른쪽 콘텐츠 메인 텍스트 로딩 확인.")
        except TimeoutException:
            pytest.fail("❌ 오른쪽 콘텐츠 메인 텍스트(로더)를 30초 내에 찾지 못했습니다.")

        try:
            scroll_elements = wait.until(
                EC.presence_of_all_elements_located(locator.ALL_SCROLL_CONTAINERS_LOCATOR))
            
            if len(scroll_elements) > 1:
                scroll_container_element = scroll_elements[1] 
                print("✅ 확인된 인덱스(1)를 사용하여 오른쪽 스크롤 요소를 선택했습니다.")
            else:
                pytest.fail(f"❌ 스크롤 컨테이너 요소가 2개 이상이 아닙니다. 현재 개수: {len(scroll_elements)}개")
            
            driver_browser.execute_script("arguments[0].focus();", scroll_container_element)
            
            last_height = -1 
            scroll_count = 0

            print("🔎 무한 스크롤을 시작합니다.")
            
            while True:
                current_height = driver_browser.execute_script(
                    "return arguments[0].scrollHeight", 
                    scroll_container_element
                )
                
                if current_height == last_height:
                    print(f"✅ 스크롤 끝에 도달했습니다. 총 {scroll_count}회 스크롤했습니다.")
                    break
                    
                driver_browser.execute_script(
                    "arguments[0].scrollTop = arguments[0].scrollHeight", 
                    scroll_container_element
                )
                
                time.sleep(1.5) 
                
                last_height = current_height
                scroll_count += 1
                
        except TimeoutException:
            pytest.fail("❌ 스크롤 컨테이너를 찾지 못하여 스크롤 실패. (타임아웃)")
        except Exception as e:
            pytest.fail(f"❌ 스크롤 중 예상치 못한 예외 발생: {e}")

        agent_page = AgentPage(driver_browser)
        wait = WebDriverWait(driver_browser, 15)
        agent_card_element = wait.until(EC.visibility_of_element_located(locator.AGENT_CARD_LOCATOR))
        
        actions = ActionChains(driver_browser)
        actions.move_to_element(agent_card_element).perform()

        hamburger_button = agent_card_element.find_element(*locator.HAMBURGER_LOCATOR_RELATIVE)
        wait.until(EC.element_to_be_clickable(hamburger_button))
        hamburger_button.click()

        delete_button = wait.until(EC.element_to_be_clickable(locator.DELETE_BUTTON_LOCATOR))
        wait.until(EC.element_to_be_clickable(delete_button))
        delete_button.click()

#TC-118 : 에이전트 삭제 취소 버튼 작동 테스트

        try:
            cancel_button = wait.until(EC.visibility_of_element_located(locator.CANCEL_BUTTON_LOCATOR))
            wait.until(EC.element_to_be_clickable(cancel_button))
            cancel_button.click()
            print("✅ '취소' 버튼 클릭 성공")
        except TimeoutException:
            assert False, "❌ 테스트 실패: 삭제 확인 모달의 '취소' 버튼을 찾지 못함"
            
        wait.until(EC.invisibility_of_element_located(locator.CANCEL_BUTTON_LOCATOR))
        print("✅ 테스트 성공: 삭제 모달이 사라져 취소가 성공적으로 완료")
        

#TC-119 : 에이전트 삭제 완료 테스트

        hamburger_button.click()
        try:
            delete_menu_button_reopen = wait.until(EC.element_to_be_clickable(locator.DELETE_BUTTON_LOCATOR))
            delete_menu_button_reopen.click()
            print("✅ 테스트 성공 : '삭제' 메뉴 재클릭")
        except TimeoutException:
             assert False, "❌ 테스트 실패: 재진입 시 드롭다운 메뉴에서 '삭제' 버튼을 찾지 못함."

        try:
            delete_button = wait.until(EC.visibility_of_element_located(locator.FINAL_DELETE_BUTTON_LOCATOR))
            wait.until(EC.element_to_be_clickable(delete_button))
            delete_button.click()
            print("✅ 테스트 성공: 최종 '삭제' 버튼 클릭 성공")
        except TimeoutException:
            assert False, "❌ 테스트 실패: 삭제 확인 모달의 최종 '삭제' 버튼을 찾지 못함"

# TC_120: 내 에이전트 기능테스트
    def test_agent_myagent(self, driver_browser): 

        agent_page = AgentPage(driver_browser)
        wait = WebDriverWait(driver_browser, 15)

        wait.until(EC.url_contains("/ai-helpy-chat/agent")) 

        try:
            my_agent_button = wait.until(EC.element_to_be_clickable(locator.MY_AGENT_LOCATOR))
            my_agent_button.click()
            print("✅ '내 에이전트' 페이지 이동 완료")
        except TimeoutException:
            assert False, "❌ 테스트 실패: '내 에이전트' 버튼을 찾을 수 없음"

        try:
            list_container = wait.until(EC.visibility_of_all_elements_located(locator.LIST_CONTAINER_LOCATOR))
            print("✅ 테스트 성공: '목록 컨테이너가 정상적으로 출력")
        except TimeoutException:
            assert False, "❌ 테스트 실패: 목록 컨테이너가 출력 되지 않음"

        try:
            first_agent_card = wait.until(EC.visibility_of_element_located(locator.MY_AGENT_CARD_LOCATOR))
            print("✅ 첫 번째 에이전트 카드 찾기 성공.")
        except TimeoutException:
             assert False, "❌ 테스트 실패: 목록에 표시할 에이전트 카드가 없음"

        try:
            first_agent_card = wait.until(EC.visibility_of_element_located(locator.MY_AGENT_CARD_LOCATOR))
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
        
        try:
            first_agent_card = wait.until(EC.visibility_of_element_located(locator.MY_AGENT_CARD_LOCATOR))
            print("✅ 첫 번째 에이전트 카드 갱신 성공.")
        except TimeoutException:
            assert False, "❌ 테스트 실패: 목록에 표시할 에이전트 카드가 없음"
        
        try:
            pen_icon_element = first_agent_card.find_element(By.XPATH, locator.PEN_BUTTON_XPATH)
            wait.until(EC.visibility_of(pen_icon_element))
            print("✅ 테스트 성공: 펜 아이콘이 정상적으로 출력됨")
        except (NoSuchElementException, TimeoutException):
            assert False, "❌ 테스트 실패: 펜 아이콘이 출력되지 않거나 카드 내에서 찾을 수 없음"
        try:
            trash_icon_element = first_agent_card.find_element(By.XPATH, locator.TRASH_BUTTON_XPATH)
            wait.until(EC.visibility_of(trash_icon_element))
            print("✅ 테스트 성공: 휴지통 아이콘이 정상적으로 출력됨")
        except (NoSuchElementException, TimeoutException):
            assert False, "❌ 테스트 실패: 휴지통 아이콘이 출력되지 않거나 카드 내에서 찾을 수 없음"
            
        print("✅ 테스트 성공")

#TC-122 : 편집 아이콘 버튼 클릭

        try:
            pen_icon_element = first_agent_card.find_element(By.XPATH, locator.PEN_BUTTON_XPATH)
            wait.until(EC.element_to_be_clickable(pen_icon_element))
            pen_icon_element.click()
            print("✅ 테스트 성공: 펜 아이콘이 정상적으로 클릭됨")
        except (NoSuchElementException, TimeoutException):
            assert False, "❌ 테스트 실패: 펜 아이콘이 클릭 되지 않음"

# TC_123: 내 에이전트 삭제테스트
    def test_agent_myagent_delete(self, driver_browser): 
        driver_browser.back()

        agent_page = AgentPage(driver_browser)
        wait = WebDriverWait(driver_browser, 15)
        wait.until(EC.url_contains("/ai-helpy-chat/agent")) 

        try:
            agent_page.click_explore_agent_button()
        except Exception as e:
            pytest.fail("❌ 에이전트 버튼 탐색 실패")

        wait.until(EC.url_contains("/ai-helpy-chat/agent")) 

        try:
            my_agent_button = wait.until(EC.element_to_be_clickable(locator.MY_AGENT_LOCATOR))
            my_agent_button.click()
            print("✅ '내 에이전트' 페이지 이동 완료")
        except TimeoutException:
            assert False, "❌ 테스트 실패: '내 에이전트' 버튼을 찾을 수 없음"

        try:
            list_container = wait.until(EC.visibility_of_all_elements_located(locator.LIST_CONTAINER_LOCATOR))
            print("✅ 테스트 성공: '목록 컨테이너가 정상적으로 출력")
        except TimeoutException:
            assert False, "❌ 테스트 실패: 목록 컨테이너가 출력 되지 않음"

        try:
            first_agent_card = wait.until(EC.visibility_of_element_located(locator.MY_AGENT_CARD_LOCATOR))
            print("✅ 첫 번째 에이전트 카드 찾기 성공.")
        except TimeoutException:
             assert False, "❌ 테스트 실패: 목록에 표시할 에이전트 카드가 없음"

        try:
            first_agent_card = wait.until(EC.visibility_of_element_located(locator.MY_AGENT_CARD_LOCATOR))
            print("✅ 첫 번째 에이전트 카드 찾기 성공.")
        except TimeoutException:
             assert False, "❌ 테스트 실패: 목록에 표시할 에이전트 카드가 없음"

        try:
            trash_icon_element = first_agent_card.find_element(By.XPATH, locator.TRASH_BUTTON_XPATH)
            wait.until(EC.element_to_be_clickable(trash_icon_element))
            trash_icon_element.click()
            print("✅ 테스트 성공: 휴지통 아이콘이 정상적으로 클릭됨")
        except (NoSuchElementException, TimeoutException):
            assert False, "❌ 테스트 실패: 휴지통 아이콘이 클릭 되지 않음"
        
        try:
            delete_button = wait.until(EC.visibility_of_element_located(locator.FINAL_DELETE_BUTTON_LOCATOR))
            wait.until(EC.element_to_be_clickable(delete_button))
            delete_button.click()
            print("✅ 테스트 성공: 최종 '삭제' 버튼 클릭 성공")
        except TimeoutException:
            assert False, "❌ 테스트 실패: 삭제 확인 모달의 최종 '삭제' 버튼을 찾지 못함"