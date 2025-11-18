import pytest
import platform
import time
from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from src.utils import locator
from selenium.webdriver import ActionChains
from selenium.common.exceptions import TimeoutException, StaleElementReferenceException
from src.pages.base_page import BasePage
from src.pages.account_page import AccountPage

class TestLoginPageCheck:
    #테스트 페이지 : https://accounts.elice.io/accounts/
    skip_test = True
    @pytest.fixture(autouse=True) 
    def setup(self, driver_browser): 
        self.driver = driver_browser 
        self.wait = WebDriverWait(self.driver, 20)
        self.actions = ActionChains(self.driver)
        self.account = AccountPage(self.driver)

        # 🚀 안정화 수정: 로그인 페이지의 핵심 요소가 클릭 가능해질 때까지 픽스쳐에서 명시적으로 대기
        try:
            self.account.wait_clickable(locator.ACCOUNT_SIGNUP_BTN)
            print("로그인 페이지 초기 로딩 및 회원가입 버튼 클릭 가능 확인 완료.")
        except TimeoutException as e:
            pytest.fail(f"픽스쳐 실패: 로그인 페이지 로딩 대기 중 Timeout 발생: {e}")
    
    def test_login_page_info(self):
        self.account.wait_presence(locator.LOGIN_EMAIL_FORM)
        element_locators = [
            locator.LOGIN_EMAIL_FORM,
            locator.LOGIN_PW_FORM,
            locator.LOGIN_BTN,
            locator.LOGIN_KAKAO,
            locator.LOGIN_SHOW_MORE
        ]
        try:
            for elements in element_locators:
                print(f"DEBUG: 찾는 요소 로케이터: {elements}")
                # wait_all_presence 대신 wait_presence를 사용하도록 통일 (단일 요소 확인)
                element_objects = self.account.wait_presence(elements)
                assert element_objects is not None, f"❌ 요소가 없습니다. 로케이터: {elements}"
            
        except Exception as e:
            print(f"오류 발생{e}")
            raise e
    
    # TC - 013
    def test_create_account_page_info(self):
        # 🚀 안정화 수정: 클릭 전 존재 대기 추가
        self.account.wait_presence(locator.ACCOUNT_SIGNUP_BTN) 
        self.account.wait_clickable(locator.ACCOUNT_SIGNUP_BTN).click()
        
        element_locator = [
            locator.SIGNUP_KAKAO_BTN,
            locator.SIGNUP_EMAIL_BTN,
            locator.SIGNUP_LOGIN_BTN,
            locator.LOGIN_SHOW_MORE
        ]
        try:
            for elements in element_locator:
                print(f"DEBUG: 찾는 요소 로케이터: {elements}")
                element_object = self.account.wait_presence(elements)
                assert element_object is not None, f"❌ 테스트 실패: 요소 로케이터 {elements}"
            self.driver.back()
        except Exception as e:
            print(f"오류 발생{e}")
            raise e
    
    # TC-014
    def test_create_account_with_kakao_page(self):
        main_window_handle = self.driver.current_window_handle
        new_tab = None

        try:
            # 🚀 안정화 수정: 클릭 전 클릭 가능 대기 추가
            self.account.wait_clickable(locator.ACCOUNT_SIGNUP_BTN) 
            self.account.wait_clickable(locator.ACCOUNT_SIGNUP_BTN).click()
            
            self.account.wait_url_contains("signup")
            initial_handles = self.driver.window_handles 
            self.account.wait_clickable(locator.SIGNUP_KAKAO_BTN).click()
            self.account.wait_new_window_opened(initial_handles)
            all_handles = self.driver.window_handles
            new_handles = [h for h in all_handles if h not in initial_handles]
            
            if new_handles:
                new_tab = new_handles[0]
                self.driver.switch_to.window(new_tab)
                assert "kakao" in self.driver.current_url, "❌ 테스트 실패: 카카오 연동 페이지를 불러오지 못했습니다."
            else:
                pytest.fail("❌ 테스트 실패: 카카오 팝업 창 핸들을 찾지 못했습니다.")

        except Exception as e:
            pytest.fail(f"❌ 테스트 실패: 오류발생 {e}")

        finally:
            if new_tab and self.driver.current_window_handle == new_tab:
                self.driver.close()
            self.driver.switch_to.window(main_window_handle)
            self.driver.back()

    # TC-015
    def test_create_account_with_email_page(self):
        try:
            self.account.wait_clickable(locator.ACCOUNT_SIGNUP_BTN).click()
            self.account.wait_url_contains("signup")
            self.account.click_stale_safe(locator.SIGNUP_EMAIL_BTN)
            email_input_field = self.account.wait_presence((By.NAME, "loginId"))
            assert email_input_field is not None, "❌ 테스트 실패: 이메일 입력 필드를 찾지 못함."
            
        except Exception as e:
            raise e
        finally:
            self.driver.back()

class TestAccountFunctions:
    # 테스트페이지: https://qaproject.elice.io/ai-helpy-chat
    @pytest.fixture(autouse=True) 
    def setup(self, driver_browser): 
        self.driver = driver_browser 
        self.wait = WebDriverWait(self.driver, 20)
        self.actions = ActionChains(self.driver)
        self.account = AccountPage(self.driver)
        
    # TC-001
    def test_credit_check(self):
        credit_button = self.account.wait_presence(locator.CREDIT_LINK)
        assert credit_button, "❌ 테스트 실패"
        print("✅ 테스트 성공!")

    # TC-002, TC-003
    def test_profile_check(self):
        check_profile = self.account.wait_presence(locator.PROFILE_BTN)
        assert check_profile, "❌ 테스트 실패"
        print("✅ 테스트 성공!")
    
    # TC-010
    def test_cs_tab_check(self):
        try:
            self.account.click_stale_safe(locator.PROFILE_BTN)
            cs_button = self.account.wait_clickable(locator.CS_BTN)
            try:
                self.account.click_stale_safe(cs_button)
                self.account.wait_frame_and_switch(locator.CS_CONTAINER)
                chat_btn = self.account.wait_clickable(locator.CS_CHAT_BTN)
                chat_btn.click()
                self.account.wait_invisibility_element(locator.CS_HEADER)
                m = self.account.wait_visibility_element(locator.CS_MESSAGE_FORM)
                assert m, "테스트 실패: 메시지창 보이지 않음"
                self.driver.switch_to.default_content()
                host_container = self.driver.find_element(*locator.CS_CONTAINER)
                # find_element 대신 find_element_by_tag_name 사용 (* 제거)
                shadow_host = host_container.find_element(By.TAG_NAME, 'div') 
                shadow_root = self.driver.execute_script('return arguments[0].shadowRoot', shadow_host)
                x_btn_selector = 'div[data-ch-testid="launcher"] > button'
                x_btn = WebDriverWait(shadow_root, 10).until(
                    EC.presence_of_element_located((By.CSS_SELECTOR, x_btn_selector)))
                x_btn.click()
                self.driver.find_element(By.TAG_NAME, "body").click()
            except:
                self.driver.find_element(By.TAG_NAME, "body").click()

        except Exception as e:
            print("테스트 실패!")
            raise e

    ### 언어설정 테스트 후, 한국어 랜딩페이지로 다시 전환
    # TC-005, TC-006
    def test_language_change_eng(self):
        try:
            self.account.start_lang_test_set(locator.LANGUAGES_ENG, locator.CREDIT_BTN_ENG, "Credit")
            self.account.reset_lang_to_kr()
        except Exception as e:
            print(f"테스트 실패: 오류 발생{e}")
            raise e
    
    # TC-007
    def test_language_change_kr(self):
        try:
            self.account.start_lang_test_set(locator.LANGUAGES_KR, locator.CREDIT_BTN_KR, "크레딧")
        except Exception as e:
            print(f"테스트 실패: 오류 발생{e}")
            raise e
    
    # TC-008
    def test_language_change_th(self):
        try:
            self.account.start_lang_test_set(locator.LANGUAGES_TH, locator.CREDIT_BTN_TH, "ครดิต")
            self.account.reset_lang_to_kr()
        except Exception as e:
            print(f"테스트 실패: 오류 발생{e}")
            raise e

    # TC-009
    def test_language_change_jp(self):
        try:
            self.account.start_lang_test_set(locator.LANGUAGES_JP, locator.CREDIT_BTN_JP, "クレジット")
            self.account.reset_lang_to_kr()
        except Exception as e:
            print(f"테스트 실패: 오류 발생{e}")
            raise e
    
       
class TestAccountInfoSettings:
    # 테스트페이지: https://qaproject.elice.io/ai-helpy-chat
    @pytest.fixture(autouse=True)
    def setup_account_page(self, driver_browser): 
        self.driver = driver_browser 
        self.wait = WebDriverWait(self.driver, 15)
        self.actions = ActionChains(self.driver)
        self.account = AccountPage(self.driver)

        test_url = "https://accounts.elice.io/"
        new_accout_page = set(self.driver.window_handles)
        self.original_window = self.driver.current_window_handle

        ### 계정페이지 이동
        self.wait.until(EC.presence_of_element_located(locator.PROFILE_BTN)).click()
        self.wait.until(EC.element_to_be_clickable(locator.ACCOUNT_MGMT)).click()
        self.wait.until(EC.new_window_is_opened(new_accout_page))
        all_tabs = self.driver.window_handles
        new_tab = [w for w in all_tabs if w != self.original_window][0]
        self.driver.switch_to.window(new_tab)
        self.account.wait_url_contains(test_url)

        yield

        try:
            current_handles = self.driver.window_handles
        
            for handle in current_handles:
                self.driver.switch_to.window(handle)
                if "account" in self.driver.current_url and handle != self.original_window:
                    self.driver.close()
            
            self.driver.switch_to.window(self.original_window)
            self.driver.find_element(By.TAG_NAME, "body").click()

        except Exception as e:
            print(f"Teardown 과정에서 오류 발생: {e}")

    # TC-021
    def test_account_mgmt_page(self,):
        test_url = "https://accounts.elice.io/"
        
        try:
            assert test_url in self.driver.current_url, "❌ 페이지 검증 실패"
            
            self.driver.switch_to.window(self.original_window)
        except Exception as e:
            try:
                self.driver.switch_to.window(self.original_window)
                self.driver.find_element(By.TAG_NAME, "body").click()
                self.driver.get("https://qaproject.elice.io/ai-helpy-chat")
            except:
                pass
            pytest.fail(f"테스트 실패:{e}")
    
    # TC-022
    def test_account_info_section_check(self):
        EXPECTED_LIST = [
            "기본 정보",
            "계정 보안",
            "본인 확인 정보",
            "소셜 연결 계정",
            "프로모션 알림",
            "선호 언어",
            "계정 탈퇴"
        ]
        SECTION_HEADERS = (By.XPATH, "//h2")
        
        try:
            header_elements = self.account.wait_all_presence(SECTION_HEADERS)
            actual_headers = [e.text.strip() for e in header_elements if e.text.strip()]
            assert all(s in actual_headers for s in EXPECTED_LIST), "❌ 일부 섹션 누락"
        except TimeoutException:
            raise AssertionError ("❌ 목록 로딩 시간 초과")
        finally:
            self.driver.close()
            self.driver.switch_to.window(self.original_window)
            self.driver.find_element(By.TAG_NAME, "body").click()
   
    # TC-023
    def test_account_mgmt_page_org(self):
        self.account.wait_presence(locator.ACCOUNT_ORG_BTN).click()
        EXPECTED_LIST = [
            "내 기관",
            "헬프 센터",
        ]
        SECTION_HEADERS = (By.CSS_SELECTOR, "h2")
        try:
            actual_headers = self.account.get_stale_safe_texts(SECTION_HEADERS)
            if not actual_headers:
                raise Exception
            assert sorted(actual_headers) == sorted(EXPECTED_LIST), f"❌ 헤더 불일치. 예상: {EXPECTED_LIST}, 실제: {actual_headers}"
            
        except Exception as e:
            print(f"테스트 실패: 오류 발생{e}")
            raise e
        finally:
            self.driver.close()
            self.driver.switch_to.window(self.original_window)
            self.driver.find_element(By.TAG_NAME, "body").click()
    
    # TC-024
    def test_verify_all_basic_info_texts(self):
        EXPECTED_BASIC_INFO = [
            "기본 정보", 
            "이름",
            "이메일",
            "휴대폰 번호",
            "비밀번호"
        ]
        ALL_TEXT_LOCATOR = (
            By.XPATH, 
            "//section[.//h2[text()='기본 정보']]//h2 | " +
            "//section[.//h2[text()='기본 정보']]//span | " +
            "//section[.//h2[text()='기본 정보']]//td | " +
            "//section[.//h2[text()='기본 정보']]//p"
        )
        try:
            elements = self.account.wait_all_presence(ALL_TEXT_LOCATOR)

            actual_texts = [
                element.text.strip() for element in elements 
                if element.text.strip() and element.text.strip() != '미인증'
            ]
            assert all(info in actual_texts for info in EXPECTED_BASIC_INFO), "❌ 테스트 실패: 기본 정보 텍스트 누락"
                
        except TimeoutException:
            raise AssertionError("❌ 기본 정보 섹션 로딩 시간 초과.")
        
        finally:
            self.driver.close()
            self.driver.switch_to.window(self.original_window)
            self.driver.find_element(By.TAG_NAME, "body").click()
    
    # TC-025
    def test_name_info_edit_to_other_name(self):
        all_btn = self.account.find_elements(*locator.AC_EDIT_BTN)

        try:
            if not all_btn:
                pytest.fail("❌ 이름 수정 버튼이 보이지 않습니다.")
            name_button = all_btn[0]
            name_button.click()
            name_input = self.account.wait_clickable((By.NAME, "fullname"))
            self.account.clear_and_type(name_input, "김토끼")
            self.account.wait_clickable(locator.NAME_EDIT_CONFIRM).click()
            edited_name = self.account.wait_text_in_element((By.XPATH, "//p[text()='김토끼']"), "김토끼")
            assert edited_name, "❌ 테스트 실패: 이름이 '김토끼'로 수정되지 않음"
            name_button = self.account.wait_clickable(locator.AC_EDIT_BTN)
            name_button.click()
            name_input = self.account.wait_clickable((By.NAME, "fullname"))
            self.account.clear_and_type(name_input, "team1a")
            self.account.wait_clickable(locator.NAME_EDIT_CONFIRM).click() # 🌟 Keys.ENTER 대신 확인 버튼 클릭
            self.account.wait_text_in_element((By.XPATH, "//p[text()='team1a']"), "team1a") # 🌟 원상복구 확인

        except Exception as e:
            print(f"테스트 실패: {e}")
            pytest.fail("❌ 이름 수정 테스트 중 예외 발생")
    
    # TC-026
    def test_name_info_edit_cancel(self):
        all_btn = self.driver.find_elements(*locator.AC_EDIT_BTN)
        try:
            if len(all_btn) > 0:
                name_button = all_btn[0]
                name_button.click()
            else:
                pytest.fail("❌ 이름 수정 버튼이 보이지 않습니다.")
            
            self.account.wait_clickable((By.NAME, "fullname"))
            self.account.wait_presence((By.XPATH, "//button[text()='취소']")).click()
            original_name = self.account.wait_text_in_element((By.XPATH, "//p[text()='team1a']"), "team1a")
            assert original_name is True, "❌ 테스트 실패: 취소되지 않음"
            
        except Exception as e:
            pytest.fail(f"❌ 동작을 정상적으로 실행하지 않음 {e}")
    
    # TC-027
    def test_email_info_edit_cancel(self):
        all_btn = self.driver.find_elements(*locator.AC_EDIT_BTN)
        try:
            # 이메일 수정 버튼이 두 번째 버튼이라고 가정
            if len(all_btn) > 1:
                name_button = all_btn[1]
                name_button.click()
            else:
                pytest.fail("❌ 이메일 수정 버튼이 보이지 않습니다.")
            
            self.account.wait_clickable((By.NAME, "to"))
            self.account.wait_presence((By.XPATH, "//button[text()='취소']")).click()
            original_email = self.account.wait_text_in_element((By.XPATH, "//p[text()='team1@elice.com']"), "team1@elice.com")
            assert original_email is True, "❌ 테스트 실패: 취소되지 않음"
            
        except Exception as e:
            pytest.fail(f"❌ 동작을 정상적으로 실행하지 않음 {e}")
    
    def test_phone_number_info_edit_cancel(self):
        all_btn = self.driver.find_elements(By.CSS_SELECTOR, "[data-testid='EditOutlinedIcon']")
        try:
            if len(all_btn) > 2:
                name_button = all_btn[2]
                name_button.click()
            else:
                pytest.fail("❌ 휴대폰 번호 수정 버튼이 보이지 않습니다.")
            
            self.account.wait_presence((By.XPATH, "//button[text()='휴대폰 인증']")) # 입력 폼 대신 인증 버튼 존재 확인
            self.account.wait_presence((By.XPATH, "//button[text()='취소']")).click()
            original_email = self.account.wait_text_in_element((By.XPATH, "//p[text()='휴대폰 번호를 등록해주세요.']"), "휴대폰 번호를 등록해주세요.")
            assert original_email is True, "❌ 테스트 실패: 취소되지 않음"
            
        except Exception as e:
            pytest.fail(f"❌ 동작을 정상적으로 실행하지 않음 {e}")

    def test_pw_info_edit_cancel(self):
        
        all_btn = self.driver.find_elements(By.CSS_SELECTOR, "[data-testid='EditOutlinedIcon']")
        try:
            if len(all_btn) > 3:
                name_button = all_btn[3]
                name_button.click()
            else:
                pytest.fail("❌ 비밀번호 수정 버튼이 보이지 않습니다.")
            
            self.account.wait_clickable((By.NAME, "password"))
            self.account.wait_presence((By.XPATH, "//button[text()='취소']")).click()
            original_email = self.account.wait_text_in_element((By.XPATH, "//p[text()='********']"), "********")
            assert original_email is True, "❌ 테스트 실패: 취소되지 않음"
            
        except Exception as e:
            pytest.fail(f"❌ 동작을 정상적으로 실행하지 않음")
    
    # TC-031
    def test_phone_verification_modal(self):
        
        btn = self.account.wait_clickable((By.XPATH, "//button[text()='휴대폰 인증']"))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", btn)
        btn.click()
        modal_container_locator = (By.CSS_SELECTOR, 'div.imp-dialog.certification-danal')

        try:
            self.account.wait_visibility_element(modal_container_locator)
            print("모달 컨테이너 팝업 확인.")
            # 닫기 버튼 로케이터 수정 및 팝업 대기 시간 10초로 줄임
            close_btn_locator = (By.CSS_SELECTOR, f'{modal_container_locator[1]} .imp-close')
            close_btn = WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(close_btn_locator))
            close_btn.click()
            self.account.wait_invisibility_element(modal_container_locator)
            print("모달 창 닫기 성공 및 사라짐 확인.")
        
        except TimeoutException as e:
                print(f"❌ 테스트 실패: 모달 컨테이너나 닫기 버튼을 찾지 못했거나 모달이 닫히지 않았습니다. 오류: {e}")
                raise e

        finally:
            pass
    # TC - 032
    def test_digital_certificate_pop_up(self):
        main_window_handle = self.driver.window_handles
        btn = self.account.wait_clickable((By.XPATH, "//button[text()='공동인증서 인증']"))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'})", btn)
        btn.click()

        try:
            self.wait.until(EC.new_window_is_opened(main_window_handle))
            all_handles = self.driver.window_handles
            new_tab = [h for h in all_handles if h not in main_window_handle][0]
            self.driver.switch_to.window(new_tab)
            assert "nice" in self.driver.current_url, "❌ 테스트 실패: 인증창을 불러오지 못했습니다."
            try:
                # 닫기 버튼 찾기 시도
                close_btn = self.account.wait_clickable((By.XPATH, "//a[text()='닫기']"))
                close_btn.click()
            except TimeoutException:
                 try:
                    # alternative close btn locator
                    close_btn_alt = self.account.wait_clickable(By.CSS_SELECTOR, "a.btnCancel[href*='close']")
                    close_btn_alt.click()
                 except:
                    # if both fail, switch back and assert window count
                    pass
                 
            self.wait.until(EC.number_of_windows_to_be(len(all_handles) - 1))
        except Exception as e:
            print(f"❌ 테스트 실패: 오류발생{e}")
        
    
    # TC-033
    def test_account_link_other_apps_list(self):
        

        # 1. 로케이터(튜플 형태)만 정의합니다. (요소를 찾지 않습니다.)
        APP_LIST_LOCATOR = (By.CSS_SELECTOR, ".MuiBox-root li[class*='css-']")
        elements = self.account.wait_all_presence(APP_LIST_LOCATOR)
        assert len(elements) > 0, "❌ 테스트 실패: 연결 가능한 앱 목록을 찾지 못했습니다."
        
        for e in elements:
            text = e.text
            # 텍스트 검증 강화
            assert "연결하기" in text or "Connect" in text, f"❌ 테스트 실패: 항목 '{text}'에서 '연결하기' 텍스트를 찾을 수 없습니다."
    
    def _click_and_verify_popup(self, service_name):
        
        original_windows = self.driver.window_handles
        
        li_locator = (By.XPATH, f"//p[text()='{service_name}']/ancestor::li[1]")
        
        li_element = self.account.wait_presence(li_locator)
        BUTTON_LOCATOR = ".//button[contains(text(), '연결하기')]"
        try:
            # wait_clickable 사용
            connect_button = self.account.wait_clickable((By.XPATH, f"{li_locator[1]}{BUTTON_LOCATOR}"))
            connect_button.click()
            
            self.wait.until(EC.number_of_windows_to_be(len(original_windows) + 1))
            
            new_windows = self.driver.window_handles
            assert len(new_windows) > len(original_windows), f"❌ 테스트 실패: '{service_name}' 클릭 후 새 창이 열리지 않았습니다."
    
            new_popup_handle = [w for w in new_windows if w not in original_windows][0]
            self.driver.switch_to.window(new_popup_handle)

            self.driver.close() # 새 창 닫기
            self.driver.switch_to.window(original_windows[0])
        except Exception as e:
            # 실패 시 명확한 에러 메시지 반환
            assert False, f"❌ 테스트 실패: {service_name} 연결 팝업 확인 중 오류 발생: {e}"

    def test_link_kakao_app(self):
        self._click_and_verify_popup("카카오")

    def test_link_naver_app(self):
        self._click_and_verify_popup("네이버")
    
    def test_link_google_app(self):
        self._click_and_verify_popup("구글")
   
    def test_link_apple_app(self):
        self._click_and_verify_popup("애플")
      
    def test_link_github_app(self):
        self._click_and_verify_popup("깃허브")
    
    def test_link_facebook_app(self):
        self._click_and_verify_popup("페이스북")
  
    def test_link_walespace_app(self):
        self._click_and_verify_popup("웨일스페이스")

    def test_link_microsoft_app(self):
        self._click_and_verify_popup("마이크로소프트")
    
    def switch_to_new_tab_and_verify(self, original_window_handles, expected_url_part, error_msg):
        self.account.wait_new_window_opened(original_window_handles)

        all_handles = self.driver.window_handles
        new_tab = [h for h in all_handles if h not in original_window_handles][0]
        self.driver.switch_to.window(new_tab)
        try:
            assert expected_url_part in self.driver.current_url, error_msg
            
        finally:
            self.driver.close()
            self.driver.switch_to.window(original_window_handles[0])
            self.wait.until(EC.number_of_windows_to_be(len(original_window_handles)))
    
    # TC-050
    def test_org_qa_page_open(self):
        original_window_handles = self.driver.window_handles
        try:
            self.account.wait_presence(locator.ACCOUNT_ORG_BTN).click()
            self.account.wait_clickable((By.CSS_SELECTOR, "a[href*='qaproject']")).click()
            self.switch_to_new_tab_and_verify(
                original_window_handles,
                "qaproject",
                "❌ 테스트 실패: 사이트 정보가 다릅니다."
            )
        except Exception as e:
            print(f"❌ 테스트 실패: 오류 발생{e}")
            raise e
    
    # TC-053
    def test_org_help_center_page_open(self):
        original_window_handles = self.driver.window_handles
        try:
            self.account.wait_presence(locator.ACCOUNT_ORG_BTN).click()
            self.account.wait_clickable((By.CSS_SELECTOR, "a[href*='helpcenter']")).click()
            self.switch_to_new_tab_and_verify(
                original_window_handles,
                "helpcenter",
                "❌ 테스트 실패: 사이트 정보가 다릅니다."
            )
        except Exception as e:
            print(f"❌ 테스트 실패: 오류 발생{e}")
            raise e
    
   # TC-041
    def test_promotion_toggle(self):
        try:
            off = self.account.wait_presence(locator.PROMOTION_BTN_OFF)
            self.driver.execute_script("arguments[0].scrollIntoView(true);", off)
            self.driver.execute_script("arguments[0].click();", off)
            self.account.wait_text_in_attribute(locator.PROMOTION_BTN_ON, "value", "true")
            on = self.account.wait_presence(locator.PROMOTION_BTN_ON)
            on.click()
            self.account.wait_text_in_attribute(locator.PROMOTION_BTN_OFF, "value", "false")
        except Exception as e:
            print(f"❌ 테스트 실패: 오류 발생{e}")
            raise e

    def select_language_preference(self, language):
        try:
            lang_prefer = self.account.wait_presence(locator.LANGUAGE_PREFERENCE_BTN)
            self.driver.execute_script("arguments[0].scrollIntoView(true);", lang_prefer)
            self.account.click_stale_safe(locator.LANGUAGE_PREFERENCE_BTN)
            self.account.click_stale_safe(language)
            self.account.click_stale_safe(locator.LANGUAGE_PREFERENCE_BTN)
            self.account.click_stale_safe(locator.LANGUAGE_PREFERENCE_KR)
            self.account.wait_text_in_element(locator.LANGUAGE_PREFERENCE_KR, "한국어 - 한국어(대한민국)")
        except Exception as e:
            print(f"❌ 테스트 실패: 오류 발생{e}")
            raise e
        
    def test_set_language_preference_to_kr(self):
            self.select_language_preference(locator.LANGUAGE_PREFERENCE_KR)

    def test_set_language_preference_to_eng(self):
            self.select_language_preference(locator.LANGUAGE_PREFERENCE_ENG)
       
    def test_set_language_preference_to_th(self):
            self.select_language_preference(locator.LANGUAGE_PREFERENCE_TH)

    def test_set_language_preference_to_jp(self):
            self.select_language_preference(locator.LANGUAGE_PREFERENCE_JP)
       
    def test_withdraw_btn(self):
        withdraw_form = self.account.wait_clickable(locator.WITHDRAW_BUTTON)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", withdraw_form)
        withdraw_form.click()
        withdraw = self.account.wait_clickable((By.NAME, "email"))
        assert withdraw, "❌ 테스트 실패: 입력 폼 나타나지 않음"
        self.account.wait_clickable((By.XPATH, "//button[text()='취소']")).click()

class TestAccountLogOut:
    @pytest.fixture(autouse=True) 
    def setup(self, driver_browser): 
        self.driver = driver_browser 
        self.wait = WebDriverWait(self.driver, 15)
        self.actions = ActionChains(self.driver)
        self.account = AccountPage(self.driver)
        
        # TC-011
    def test_account_logout(self):
        self.account.wait_clickable(locator.PROFILE_BTN).click()
        logout = self.account.wait_visibility_element(locator.LOGOUT_BTN)
        self.driver.execute_script("arguments[0].click();", logout)
        url_changed = self.account.wait_url_contains("accounts")
        assert url_changed, "❌ 로그아웃 후 'accounts' URL로 이동하는 데 실패했습니다."