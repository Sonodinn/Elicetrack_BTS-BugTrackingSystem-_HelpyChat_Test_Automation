import pytest
import time
import platform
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
from src.pages.base_page import BasePage

          
class TestAgent:
    
    @pytest.fixture(scope="class")
    def base_page_instance(self, driver_browser):
        """driver_browser Fixture를 받아 BasePage 인스턴스를 생성하고 반환합니다."""
        return BasePage(driver_browser)

# TC_109: 에이전트 버튼 탐색
    def test_agent_find(self, base_page_instance): 
        base_page = base_page_instance
        
        try:
            # 💡 BasePage.click_stale_safe 사용
            base_page.click_stale_safe(locator.FIND_AGENT_BUTTON_LOCATOR, attempts=3)
            print("✅ 테스트 성공: 에이전트 탐색 버튼 클릭 성공")
            
        except TimeoutException as e:
            print(f"❌ 버튼 클릭 시간 초과: {e}")
            pytest.fail("에이전트 탐색 버튼을 찾거나 클릭할 수 없습니다.")
        except StaleElementReferenceException as e:
            print(f"❌ StaleElementReferenceException: {e}")
            pytest.fail("버튼 클릭 중 모든 시도가 실패했습니다.")
        except Exception as e:
            raise e
            
        # 💡 BasePage.wait_url_contains 사용
        try:
            base_page.wait_url_contains("/ai-helpy-chat/agent", timeout=15)
        except TimeoutException:
            pytest.fail("URL이 '/ai-helpy-chat/agent'를 포함하지 않습니다. 페이지 전환 실패.")
            
# TC_110: 에이전트 검색
    def test_agent_search(self, base_page_instance): 
        base_page = base_page_instance
        
        system_key = Keys.COMMAND if platform.system() == 'Darwin' else Keys.CONTROL
        
        SEARCH_TERM_NO_RESULT = "나나"
        EXPECTED_NO_RESULT_TEXT = "검색 결과가 없습니다." 
        
        search_box = base_page.wait_clickable(locator.SEARCH_INPUT_SELECTOR)
        search_box.send_keys(SEARCH_TERM_NO_RESULT)
        base_page.wait_text_in_element_value(locator.SEARCH_INPUT_SELECTOR, SEARCH_TERM_NO_RESULT)
        print(f"'{SEARCH_TERM_NO_RESULT}' 입력 완료")
        
        try:
            no_result_element = base_page.wait_visibility_element(locator.NO_RESULT_LOCATOR)
            
            print("✅ 테스트 성공: '나나' 검색 후 '결과 없음' 메시지 확인")
            assert EXPECTED_NO_RESULT_TEXT in no_result_element.text.strip(), \
                        "❌ 테스트 실패: 텍스트 출력이 안됨"
        
        except TimeoutException:
            pytest.fail("❌ 테스트 실패: 검색 결과 없음 메시지 요소가 15초 내에 표시되지 않음")
        except Exception:
            pytest.fail("❌ 테스트 실패: 검색 결과 없음 요소를 찾지 못함") 

        search_box = base_page.wait_clickable(locator.SEARCH_INPUT_SELECTOR)
        search_box.send_keys(system_key + "a")
        search_box.send_keys(Keys.DELETE)
        base_page.wait_text_in_element_value(locator.SEARCH_INPUT_SELECTOR, "")
        print("🗑️ 입력 내용 삭제 완료")
        
        SEARCH_TERM_SUCCESS = "엘리스" 
        search_box.send_keys(SEARCH_TERM_SUCCESS)
        base_page.wait_text_in_element_value(locator.SEARCH_INPUT_SELECTOR, SEARCH_TERM_SUCCESS)
        print(f"'{SEARCH_TERM_SUCCESS}' 입력 완료") 
            
        try:
            base_page.wait_text_in_element(locator.RESULT_TITLE_LOCATOR, SEARCH_TERM_SUCCESS)
            first_title_element = base_page.find_element(locator.RESULT_TITLE_LOCATOR)
            first_title_text = first_title_element.text.strip()
            
            assert SEARCH_TERM_SUCCESS in first_title_text, \
                f"❌ 테스트 실패: 검색 결과 제목에 '{SEARCH_TERM_SUCCESS}' 텍스트가 없음. 실제 텍스트: {first_title_text[:50]}..."
            
            print(f"✅ 테스트 성공: 결과 확인 성공! (제목: '{first_title_element.text.strip()}' 확인 완료)")
            
        except TimeoutException:
            pytest.fail(f"❌ 테스트 실패: '{SEARCH_TERM_SUCCESS}' 텍스트가 포함된 제목 요소가 15초 내에 표시되지 않음")

        search_box = base_page.wait_clickable(locator.SEARCH_INPUT_SELECTOR)
        search_box.send_keys(system_key + "a")
        search_box.send_keys(Keys.DELETE)
        base_page.wait_text_in_element_value(locator.SEARCH_INPUT_SELECTOR, "")
        print("🗑️ 입력 내용 삭제 완료")

        time.sleep(1)

# TC_111: 에이전트 생성 기능 테스트
    def test_agent_build(self, base_page_instance):
        
        base_page = base_page_instance
        agent_page = AgentPage(base_page.driver)

        try:
            base_page.wait_url_contains("/ai-helpy-chat/agent", timeout=15)
        except TimeoutException:
             pytest.fail("❌ 테스트 실패: URL이 에이전트 페이지를 포함하지 않습니다.")

        try:
            base_page.click_stale_safe(locator.BUILD_LOCATOR, attempts=3)
            print("✅ 만들기 버튼 클릭 완료")
        except TimeoutException:
            assert False, "❌ 테스트 실패: 만들기 버튼을 찾지 못함"
        except StaleElementReferenceException:
            pytest.fail("❌ 테스트 실패: 만들기 버튼 클릭 중 모든 시도가 실패했습니다.")
        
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
    def test_agent_preview(self, base_page_instance):
        
        base_page = base_page_instance
        
        base_page.driver.back() 

        try:
            base_page.wait_url_contains("/ai-helpy-chat/agent", timeout=15)
        except TimeoutException:
            pytest.fail("❌ 테스트 실패: 뒤로 가기 후 에이전트 목록 URL을 찾을 수 없습니다.")

        try:
            base_page.click_stale_safe(locator.BUILD_LOCATOR, attempts=3)
            print("✅ 만들기 버튼 클릭 완료")
        except TimeoutException:
            pytest.fail("❌ 테스트 실패: 만들기 버튼을 찾을 수 없습니다.")
        except StaleElementReferenceException:
            pytest.fail("❌ 테스트 실패: 만들기 버튼 클릭 중 모든 시도가 실패했습니다.")

        username_field = base_page.wait_presence(locator.NAME_LOCATOR)
        username_field.send_keys("여행가이드 봇")
        
        EXPECTED_TEXT = "여행가이드 봇"
        try:
            base_page.wait_text_in_element(locator.PREVIEW_TEXT_LOCATOR, EXPECTED_TEXT, timeout=15)
            
            preview_element = base_page.find_element(locator.PREVIEW_TEXT_LOCATOR)

            assert preview_element.text.strip() == EXPECTED_TEXT, \
                 f"❌ 테스트 실패: 미리보기에 텍스트가 올바르게 반영되지 않음. 실제 텍스트: '{preview_element.text.strip()}'"
            
            print("✅ 테스트 성공: 미리보기에 반영됨")
            
        except TimeoutException as e:
            pytest.fail("❌ 테스트 실패: 미리보기에 텍스트가 15초 내에 반영되지 않음")

# TC_113: 에이전트 공개설정 기능 테스트
    def test_agent_publicsetting(self, base_page_instance):
        
        base_page = base_page_instance

        base_page.driver.back()
        
        try:
            base_page.wait_url_contains("/ai-helpy-chat/agent", timeout=15) 
        except TimeoutException:
            pytest.fail("❌ 테스트 실패: 뒤로 가기 후 에이전트 목록 URL을 찾을 수 없습니다.")
        
        try:
            # 💡 BasePage.click_stale_safe 사용
            base_page.click_stale_safe(locator.BUILD_LOCATOR, attempts=3)
            print("✅ 만들기 버튼 클릭 완료")
        except Exception:
            pytest.fail(f"❌ 테스트 실패: 만들기 버튼을 찾거나 클릭할 수 없습니다.")

        username_field = base_page.wait_presence(locator.NAME_LOCATOR)
        username_field.send_keys("가사로 노래찾기")
        print("✅ 이름 입력 완료")

        description_field = base_page.wait_presence(locator.DESCRIPTION_LOCATOR)
        description_field.send_keys("가사를 입력하면 해당 노래를 찾아주는 에이전트입니다.")
        print("✅ 설명 입력 완료")

        systemPrompt_field = base_page.wait_presence(locator.SYSTEM_PROMPT_LOCATOR)
        systemPrompt_field.send_keys("가사를 입력하면 제목-가수이름을 출력, 정확하지 않은 가사여도 90% 비슷한 노래 가사를 찾아서 출력함")
        print("✅ 규칙 입력 완료")
        
        startConversation_field = base_page.wait_presence(locator.CONVERSATION_LOCATOR)
        startConversation_field.send_keys("가사를 입력하세요")
        print("✅ 시작 대화 입력 완료")
        
        try:
            base_page.click_stale_safe(locator.MAKE_BTN_LOCATOR, attempts=3)
            print("✅ '만들기' 버튼 클릭 완료")
        except Exception:
            pytest.fail("❌ 테스트 실패: 만들기 버튼 클릭 불가.")

        try:
            base_page.click_stale_safe(locator.CLICK_ORGANIZATION_BTN_LOCATOR, attempts=3)
        except Exception:
            pytest.fail("❌ 테스트 실패: 기관 내 공유 버튼 클릭 불가.")

        try:
            base_page.click_stale_safe(locator.CLICK_PUBLIC_BTN_LOCATOR, attempts=3)
        except Exception:
            pytest.fail("❌ 테스트 실패: 나만 보기 버튼 클릭 불가.")
        
        try:
            base_page.click_stale_safe(locator.SAVE_BTN_LOCATOR, attempts=3)
            print("✅ 최종 '저장/게시' 버튼 클릭 완료")
        except Exception:
            pytest.fail("❌ 테스트 실패: 최종 저장 버튼을 찾지 못함")

        print("✅ 에이전트 생성 완료 및 테스트 종료")

# TC_114: 에이전트 오류 메세지 테스트
    def test_agent_message(self, base_page_instance):

        base_page = base_page_instance

        base_page.driver.back()
        
        try:
            base_page.wait_url_contains("/ai-helpy-chat/agent", timeout=15) 
        except TimeoutException:
            pytest.fail("❌ 테스트 실패: 뒤로 가기 후 에이전트 목록 URL을 찾을 수 없습니다.")

        try:
            base_page.click_stale_safe(locator.BUILD_LOCATOR, attempts=3)
            print("✅ 테스트 성공: 만들기 버튼 클릭 완료")
        except Exception:
            pytest.fail("❌ 테스트 실패: 만들기 버튼을 찾거나 클릭할 수 없습니다.")

        description_field = base_page.wait_presence(locator.DESCRIPTION_LOCATOR)
        description_field.send_keys("가사를 입력하면 해당 노래를 찾아주는 에이전트입니다.")
        print("✅ 설명 입력 완료")

        expected_text = "이름을 입력해주세요"
        
        try:
            error_message_element = base_page.wait_visibility_element(
                locator.ERROR_NAME_MESSAGE_LOCATOR, 
                timeout=15
            )
            
            actual_text = error_message_element.text.strip()
            
            assert actual_text == expected_text, \
                f"❌ 경고 텍스트 불일치. 예상: '{expected_text}', 실제: '{actual_text}'"
                
            print(f"✅ 테스트 성공: 이름 경고 메시지가 정상적으로 출력됨. ('{expected_text}' 확인)")
            
        except TimeoutException:
            pytest.fail("❌ 테스트 실패: 이름 경고 메시지를 찾지 못함 (Timeout)")
        except Exception as e:
            raise e

        expected_text_rule = "규칙을 입력해주세요"

        try:
            error_message_element = base_page.wait_visibility_element(
                locator.ERROR_SYSTEMPROMPT_MESSAGE_LOCATOR,
                timeout=15
            )
            
            actual_text = error_message_element.text.strip()
            
            assert actual_text == expected_text_rule, \
                f"❌ 경고 텍스트 불일치. 예상: '{expected_text_rule}', 실제: '{actual_text}'"
                
            print(f"✅ 테스트 성공: 규칙 경고 메시지가 정상적으로 출력됨. ('{expected_text_rule}' 확인)")
        
        except TimeoutException:
            pytest.fail("❌ 테스트 실패: 규칙 경고 메시지를 찾지 못함 (Timeout)")
        except Exception as e:
            raise e
        
# TC_115: 에이전트 조회 기능 테스트 
    def test_agent_inquiry(self, base_page_instance):
        
        base_page = base_page_instance
        agent_page = AgentPage(base_page.driver)

        base_page.driver.back()

        try:
            base_page.wait_url_contains("/ai-helpy-chat/agent", timeout=15) 
        except TimeoutException:
            pytest.fail("❌ 테스트 실패: 뒤로 가기 후 에이전트 목록 URL을 찾을 수 없습니다.")

        try:
            base_page.click_stale_safe(locator.BUILD_LOCATOR, attempts=3)
            print("✅ 테스트 성공: 만들기 버튼 클릭 완료")
        except Exception:
            pytest.fail("❌ 테스트 실패: 만들기 버튼을 찾거나 클릭할 수 없습니다.")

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

        print("✅ 에이전트 생성 완료")

        try:
            base_page.click_stale_safe(locator.CHAT_START_BUTTON_LOCATOR, attempts=3)
            print("✅ '채팅 시작하기' 버튼 클릭 성공")

        except TimeoutException:
            pytest.fail("❌ 테스트 실패: '채팅 시작하기' 버튼을 찾지 못함. (Timeout)")
        except Exception:
            pytest.fail("❌ 테스트 실패: '채팅 시작하기' 버튼 클릭 중 오류 발생.")

# TC_116: 에이전트 수정 기능 테스트
    def test_agent_modify(self, base_page_instance):

        base_page = base_page_instance
        agent_page = AgentPage(base_page.driver)
        driver = base_page.driver
        system_key = Keys.COMMAND if platform.system() == 'Darwin' else Keys.CONTROL

        try:
            agent_page.click_explore_agent_button() 
        except Exception:
            pytest.fail("❌ 에이전트 버튼 탐색 실패")
            
        base_page.wait_url_contains("/ai-helpy-chat/agent", timeout=15)
        
        try:
            base_page.wait_presence(locator.RIGHT_CONTENT_CONTAINER, timeout=10)
            print("✅ 오른쪽 콘텐츠 메인 텍스트 로딩 확인.")
        except TimeoutException:
            pytest.fail("❌ 오른쪽 콘텐츠 메인 텍스트(로더)를 10초 내에 찾지 못했습니다.")

        try:
            scroll_elements = base_page.wait_all_presence(locator.ALL_SCROLL_CONTAINERS_LOCATOR)
            
            if len(scroll_elements) > 1:
                scroll_container_element = scroll_elements[1] 
                print("✅ 확인된 인덱스(1)를 사용하여 오른쪽 스크롤 요소를 선택했습니다.")
            else:
                pytest.fail(f"❌ 스크롤 컨테이너 요소가 2개 이상이 아닙니다. 현재 개수: {len(scroll_elements)}개")
            
            driver.execute_script("arguments[0].focus();", scroll_container_element)
            
            last_height = -1 
            scroll_count = 0

            print("🔎 무한 스크롤을 시작합니다.")
            
            while True:
                current_height = driver.execute_script(
                    "return arguments[0].scrollHeight", 
                    scroll_container_element
                )
                
                if current_height == last_height:
                    print(f"✅ 스크롤 끝에 도달했습니다. 총 {scroll_count}회 스크롤했습니다.")
                    break
                    
                driver.execute_script(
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

        
        agent_card_element = base_page.wait_visibility_element(locator.AGENT_CARD_LOCATOR)
        actions = ActionChains(driver)
        actions.move_to_element(agent_card_element).perform()

        hamburger_button = agent_card_element.find_element(*locator.HAMBURGER_LOCATOR_RELATIVE)
        
        base_page.wait_clickable(hamburger_button)
        hamburger_button.click() 

        try:
            base_page.click_stale_safe(locator.EDIT_BUTTON_LOCATOR, attempts=3)
        except Exception:
            pytest.fail("❌ 테스트 실패: 수정 버튼을 찾거나 클릭할 수 없습니다.")
        
#TC-117: 이름 수정 및 업데이트/저장
        
        username_field = base_page.wait_presence(locator.NAME_LOCATOR)
        username_field.send_keys(system_key+"a")
        username_field.send_keys(Keys.DELETE)
        username_field.send_keys("노래찾기")

        try:
            base_page.click_stale_safe(locator.UPDATE_BTN_LOCATOR, attempts=3)
            print("✅ '업데이트' 버튼 클릭 완료")
        except Exception:
            pytest.fail("❌ 테스트 실패: '업데이트' 버튼을 못찾음")

        try:
            base_page.click_stale_safe(locator.SAVE_BTN_LOCATOR, attempts=3)
            print("✅ 최종 '저장/게시' 버튼 클릭 완료")
        except Exception:
            pytest.fail("❌ 테스트 실패: '저장/게시' 버튼을 못찾음")

# TC_118: 에이전트 삭제 기능 테스트
    def test_agent_delete(self, base_page_instance):
        
        base_page = base_page_instance
        driver = base_page.driver

        driver.back()
        
        base_page.wait_url_contains("/ai-helpy-chat/agent", timeout=15)
        
        try:
            base_page.wait_presence(locator.RIGHT_CONTENT_CONTAINER, timeout=10)
            print("✅ 오른쪽 콘텐츠 메인 텍스트 로딩 확인.")
        except TimeoutException:
            pytest.fail("❌ 오른쪽 콘텐츠 메인 텍스트(로더)를 10초 내에 찾지 못했습니다.")

        try:
            scroll_elements = base_page.wait_all_presence(locator.ALL_SCROLL_CONTAINERS_LOCATOR)
            
            if len(scroll_elements) > 1:
                scroll_container_element = scroll_elements[1] 
                print("✅ 확인된 인덱스(1)를 사용하여 오른쪽 스크롤 요소를 선택했습니다.")
            else:
                pytest.fail(f"❌ 스크롤 컨테이너 요소가 2개 이상이 아닙니다. 현재 개수: {len(scroll_elements)}개")
            
            driver.execute_script("arguments[0].focus();", scroll_container_element)
            
            last_height = -1 
            scroll_count = 0

            print("🔎 무한 스크롤을 시작합니다.")
            
            while True:
                current_height = driver.execute_script(
                    "return arguments[0].scrollHeight", 
                    scroll_container_element
                )
                
                if current_height == last_height:
                    print(f"✅ 스크롤 끝에 도달했습니다. 총 {scroll_count}회 스크롤했습니다.")
                    break
                    
                driver.execute_script(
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
        
        agent_card_element = base_page.wait_visibility_element(locator.AGENT_CARD_LOCATOR)
        
        actions = ActionChains(driver)
        actions.move_to_element(agent_card_element).perform()

        hamburger_button = agent_card_element.find_element(*locator.HAMBURGER_LOCATOR_RELATIVE)
        
        base_page.wait_clickable(hamburger_button)
        hamburger_button.click()

        try:
            base_page.click_stale_safe(locator.DELETE_BUTTON_LOCATOR, attempts=3)
        except Exception:
            pytest.fail("❌ 테스트 실패: 드롭다운 메뉴에서 삭제 버튼을 찾거나 클릭할 수 없습니다.")
        
        
        try:
            base_page.click_stale_safe(locator.CANCEL_BUTTON_LOCATOR, attempts=3)
            print("✅ '취소' 버튼 클릭 성공")
        except Exception:
            pytest.fail("❌ 테스트 실패: 삭제 확인 모달의 '취소' 버튼을 찾지 못함")
            
        base_page.wait_invisibility_element(locator.CANCEL_BUTTON_LOCATOR)
        print("✅ 테스트 성공: 삭제 모달이 사라져 취소가 성공적으로 완료")
                
#TC-119: 에이전트 삭제 완료 테스트
        agent_card_element_reopen = base_page.wait_visibility_element(locator.AGENT_CARD_LOCATOR)
        
        actions.move_to_element(agent_card_element_reopen).perform()
        
        hamburger_button_reopen = agent_card_element_reopen.find_element(*locator.HAMBURGER_LOCATOR_RELATIVE)
        
        try:
            base_page.wait_clickable(hamburger_button_reopen, timeout=5)
            hamburger_button_reopen.click()
        except Exception:
            pytest.fail("❌ 테스트 실패: 삭제 모달 취소 후 햄버거 버튼 재클릭 불가.")
        
        try:
            base_page.click_stale_safe(locator.DELETE_BUTTON_LOCATOR, attempts=3)
            print("✅ 테스트 성공 : '삭제' 메뉴 재클릭")
        except Exception:
             pytest.fail("❌ 테스트 실패: 재진입 시 드롭다운 메뉴에서 '삭제' 버튼을 찾지 못함.")

        try:
            base_page.click_stale_safe(locator.FINAL_DELETE_BUTTON_LOCATOR, attempts=3)
            print("✅ 테스트 성공: 최종 '삭제' 버튼 클릭 성공")
        except Exception:
            pytest.fail("❌ 테스트 실패: 삭제 확인 모달의 최종 '삭제' 버튼을 찾지 못함")

# TC_120: 내 에이전트 기능테스트
    def test_agent_myagent(self, base_page_instance): 
        
        base_page = base_page_instance
        base_page.wait_url_contains("/ai-helpy-chat/agent", timeout=15) 

        try:
            base_page.click_stale_safe(locator.MY_AGENT_LOCATOR, attempts=3)
            print("✅ '내 에이전트' 페이지 이동 완료")
        except Exception:
            pytest.fail("❌ 테스트 실패: '내 에이전트' 버튼을 찾거나 클릭할 수 없음")

        try:
            base_page.wait_visibility_all_element(locator.LIST_CONTAINER_LOCATOR)
            print("✅ 테스트 성공: '목록 컨테이너가 정상적으로 출력")
        except TimeoutException:
            pytest.fail("❌ 테스트 실패: 목록 컨테이너가 출력 되지 않음")

        try:
            first_agent_card = base_page.wait_visibility_element(locator.MY_AGENT_CARD_LOCATOR)
            print("✅ 첫 번째 에이전트 카드 찾기 성공.")
        except TimeoutException:
             pytest.fail("❌ 테스트 실패: 목록에 표시할 에이전트 카드가 없음")

#TC-121 : 출력된 에이전트 별 제목, 공개범위, 편집 아이콘, 삭제 아이콘 확인  
        try:
            first_agent_card.find_element(By.CSS_SELECTOR, "p.MuiTypography-body1") 
            first_agent_card.find_element(By.CSS_SELECTOR, "span.MuiTypography-caption") 
            print("✅ 테스트 성공: 에이전트 제목 및 공개범위 텍스트 출력 확인")
        except NoSuchElementException:
             pytest.fail("❌ 테스트 실패: 에이전트 제목 또는 공개범위 텍스트 요소를 찾지 못함")
        
        try:
            pen_icon_element = first_agent_card.find_element(*locator.PEN_BUTTON_LOCATOR)
            assert pen_icon_element.is_displayed(), "펜 아이콘이 화면에 표시되지 않음"
            print("✅ 테스트 성공: 펜 아이콘이 정상적으로 출력됨")
        except (NoSuchElementException, AssertionError):
            pytest.fail("❌ 테스트 실패: 펜 아이콘이 출력되지 않거나 카드 내에서 찾을 수 없음")
            
        try:
            trash_icon_element = first_agent_card.find_element(*locator.TRASH_BUTTON_LOCATOR)
            assert trash_icon_element.is_displayed(), "휴지통 아이콘이 화면에 표시되지 않음"
            print("✅ 테스트 성공: 휴지통 아이콘이 정상적으로 출력됨")
        except (NoSuchElementException, AssertionError):
            pytest.fail("❌ 테스트 실패: 휴지통 아이콘이 출력되지 않거나 카드 내에서 찾을 수 없음")
            
        print("✅ TC-121 테스트 성공")

#TC-122 : 편집 아이콘 버튼 클릭
        try:
            pen_icon_element = first_agent_card.find_element(*locator.PEN_BUTTON_LOCATOR)
            WebDriverWait(base_page.driver, 5).until(EC.element_to_be_clickable(pen_icon_element))
            pen_icon_element.click()
            
            print("✅ 테스트 성공: 펜 아이콘이 정상적으로 클릭됨")
        except (NoSuchElementException, TimeoutException):
            pytest.fail("❌ 테스트 실패: 펜 아이콘이 클릭 되지 않음")

# TC_123: 내 에이전트 삭제테스트
    def test_agent_myagent_delete(self, base_page_instance): 
        
        base_page = base_page_instance
        base_page.driver.back()
        base_page.wait_url_contains("/ai-helpy-chat/agent", timeout=15) 

        try:
            agent_page = AgentPage(base_page.driver) 
            agent_page.click_explore_agent_button()
        except Exception:
            pytest.fail("❌ 에이전트 버튼 탐색 실패")

        base_page.wait_url_contains("/ai-helpy-chat/agent", timeout=15) 

        try:
            base_page.click_stale_safe(locator.MY_AGENT_LOCATOR, attempts=3)
            print("✅ '내 에이전트' 페이지 이동 완료")
        except Exception:
            pytest.fail("❌ 테스트 실패: '내 에이전트' 버튼을 찾거나 클릭할 수 없음")

        try:
            base_page.wait_visibility_all_element(locator.LIST_CONTAINER_LOCATOR)
            print("✅ 테스트 성공: '목록 컨테이너가 정상적으로 출력")
        except TimeoutException:
            pytest.fail("❌ 테스트 실패: 목록 컨테이너가 출력 되지 않음")

        try:
            first_agent_card = base_page.wait_visibility_element(locator.MY_AGENT_CARD_LOCATOR)
            print("✅ 첫 번째 에이전트 카드 찾기 성공.")
        except TimeoutException:
             pytest.fail("❌ 테스트 실패: 목록에 표시할 에이전트 카드가 없음")
        
        try:
            trash_icon_element = first_agent_card.find_element(*locator.TRASH_BUTTON_LOCATOR)
            
            WebDriverWait(base_page.driver, 10).until(EC.element_to_be_clickable(trash_icon_element))
            trash_icon_element.click()
            print("✅ 테스트 성공: 휴지통 아이콘이 정상적으로 클릭됨")
            
        except (NoSuchElementException, TimeoutException):
            pytest.fail("❌ 테스트 실패: 휴지통 아이콘이 클릭 되지 않음")
            
        try:
            base_page.click_stale_safe(locator.FINAL_DELETE_BUTTON_LOCATOR, attempts=3)
            print("✅ 테스트 성공: 최종 '삭제' 버튼 클릭 성공")
        except Exception:
            pytest.fail("❌ 테스트 실패: 삭제 확인 모달의 최종 '삭제' 버튼을 찾지 못함")