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
from selenium.common.exceptions import TimeoutException
from selenium.common.exceptions import NoSuchElementException

class TestLoginPageCheck:
    #테스트 페이지 : https://accounts.elice.io/accounts/
    skip_test = True
    
    @pytest.fixture(autouse=True) 
    def setup(self, driver_browser): 
        self.driver = driver_browser 
        self.wait = WebDriverWait(self.driver, 15)
        self.actions = ActionChains(self.driver)
        self.driver.get("https://accounts.elice.io/accounts/")
    
    def test_login_page_info(self):
        try:
            self.wait.until(EC.presence_of_element_located(locator.LOGIN_LOGO_IMG)), "❌ 로고 이미지가 없습니다."
            self.driver.find_element(*locator.LOGIN_EMAIL_FORM)
            self.driver.find_element(*locator.LOGIN_PW_FORM)
            self.driver.find_element(*locator.LOGIN_BTN)
            self.driver.find_element(*locator.LOGIN_KAKAO)
            self.driver.find_element(*locator.LOGIN_SHOW_MORE)
        except Exception as e:
            print(f"오류 발생{e}")
    
    # TC - 013
    def test_create_account_page_info(self):
        try:
            self.wait.until(EC.element_to_be_clickable(locator. ACCOUNT_SIGNUP_BTN)).click()
            assert self.wait.until(EC.presence_of_element_located(locator.SIGNUP_KAKAO_BTN)), "❌ 카카오 가입버튼이 없습니다."
            assert self.wait.until(EC.presence_of_element_located(locator.SIGNUP_EMAIL_BTN)), "❌ 이메일 가입버튼이 없습니다.."
            assert self.wait.until(EC.presence_of_element_located(locator.LOGIN_BTN)), "❌ 로그인 버튼이 없습니다."
            assert self.wait.until(EC.presence_of_element_located(locator.LOGIN_SHOW_MORE)), "❌ '더보기' 버튼이 없습니다."
            self.driver.back()
        except Exception as e:
            print(f"오류 발생{e}")
    

    # TC-014
    def test_create_account_with_kakao_page(self):
        main_window_handle = self.driver.current_window_handle
        new_tab = None

        try:

            e1 = self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "a[href*='accounts/signup']"))).click()
            self.wait.until(EC.url_contains("signup"))
        
            initial_handles = self.driver.window_handles 

            e2 = self.wait.until(EC.element_to_be_clickable(locator.SIGNUP_KAKAO_BTN)).click()

            self.wait.until(EC.new_window_is_opened(initial_handles))

            all_handles = self.driver.window_handles
    
            new_handles = [h for h in all_handles if h not in initial_handles]
            
            if new_handles:
                new_tab = new_handles[0]
                self.driver.switch_to.window(new_tab)
                assert "kakao" in self.driver.current_url, "❌테스트 실패: 연동 페이지를 불러오지 못했습니다."
            else:
                pytest.fail("❌테스트 실패: 카카오 팝업 창 핸들을 찾지 못했습니다.")

        except Exception as e:
            pytest.fail(f"❌테스트 실패: 오류발생 {e}")

        finally:
            if new_tab and self.driver.current_window_handle == new_tab:
                self.driver.close()
            self.driver.switch_to.window(main_window_handle)

    # TC-015
    def test_create_account_with_email_page(self):
    
        try:
            self.wait.until(EC.element_to_be_clickable(locator.ACCOUNT_SIGNUP_BTN)).click()
            self.wait.until(EC.url_contains("signup"))
            self.wait.until(EC.element_to_be_clickable(locator.SIGNUP_EMAIL_BTN)).click()
            a = self.wait.until(EC.presence_of_element_located((By.NAME, "loginId")))
            assert a, "테스트 실패"
            
        except Exception as e:
            raise e
    

class TestAccountFunctions:
    # 테스트페이지: https://qaproject.elice.io/ai-helpy-chat
    @pytest.fixture(autouse=True) 
    def setup(self, driver_browser): 
        self.driver = driver_browser 
        self.wait = WebDriverWait(self.driver, 20)
        self.actions = ActionChains(self.driver)
        
    # TC-001
    def test_credit_check(self):
        credit_button = self.wait.until(EC.presence_of_element_located(locator.CREDIT_LINK))
        assert credit_button, "❌테스트 실패"
        print("✅테스트 성공!")

    # TC-002, TC-003
    def test_profile_check(self):
        check_profile =  self.wait.until(EC.presence_of_element_located(locator.PROFILE_BTN))
        assert check_profile, "❌테스트 실패"
        print("✅테스트 성공!")
    

    ### 언어설정 테스트 후, 한국어 랜딩페이지로 다시 전환
    def reset_lang_to_kr(self):
        try:
            self.wait.until(EC.element_to_be_clickable(locator.PROFILE_BTN)).click()
            self.wait.until(EC.element_to_be_clickable(locator.LANGUAGES_BTN)).click()
            self.wait.until(EC.element_to_be_clickable(locator.LANGUAGES_KR)).click()
            self.wait.until(EC.text_to_be_present_in_element(locator.CREDIT_BTN_KR, "크레딧"))
        except:
            print(f"❌언어 초기화 실패")

    # TC-005, TC-006
    def test_language_change_eng(self):
        self.wait.until(EC.element_to_be_clickable(locator.PROFILE_BTN)).click()
        self.wait.until(EC.element_to_be_clickable(locator.LANGUAGES_BTN)).click()
        self.wait.until(EC.element_to_be_clickable(locator.LANGUAGES_ENG)).click()
        self.wait.until(EC.text_to_be_present_in_element(locator.CREDIT_BTN_ENG, "Credit"))
        self.reset_lang_to_kr()
    
    # TC-007
    def test_language_change_kr(self):
        self.wait.until(EC.element_to_be_clickable(locator.PROFILE_BTN)).click()
        self.wait.until(EC.element_to_be_clickable(locator.LANGUAGES_BTN)).click()
        self.wait.until(EC.element_to_be_clickable(locator.LANGUAGES_KR)).click()
        self.wait.until(EC.text_to_be_present_in_element(locator.CREDIT_BTN_KR, "크레딧"))
        self.reset_lang_to_kr()
    
    # TC-008
    def test_language_change_th(self):
        self.wait.until(EC.element_to_be_clickable(locator.PROFILE_BTN)).click()
        self.wait.until(EC.element_to_be_clickable(locator.LANGUAGES_BTN)).click()
        self.wait.until(EC.element_to_be_clickable(locator.LANGUAGES_TH)).click()
        self.wait.until(EC.text_to_be_present_in_element(locator.CREDIT_BTN_TH, "เครดิต"))
        self.reset_lang_to_kr()

    # TC-009
    def test_language_change_jp(self):
        self.wait.until(EC.element_to_be_clickable(locator.PROFILE_BTN)).click()
        self.wait.until(EC.element_to_be_clickable(locator.LANGUAGES_BTN)).click()
        self.wait.until(EC.element_to_be_clickable(locator.LANGUAGES_JP)).click()
        self.wait.until(EC.text_to_be_present_in_element(locator.CREDIT_BTN_JP, "クレジット"))
        self.reset_lang_to_kr()
    
    #TC-010
    # def test_cs_tab_check(self):
        
    #     try:
    #         self.wait.until(EC.element_to_be_clickable(locator.PROFILE_BTN)).click()

    #         cs_button = self.wait.until(EC.element_to_be_clickable(locator.CS_BTN))
    #         try:
    #             cs_button.click()
    #         except Exception:
    #             self.driver.execute_script("arguments[0].click();", cs_button)
    #         self.wait.until(EC.frame_to_be_available_and_switch_to_it(locator.CS_CONTAINER))
    #         self.wait.until(EC.element_to_be_clickable(locator.CS_CHAT_BTN)).click()
    #         self.wait.until(EC.invisibility_of_element(locator.CS_HEADER))
    #         m = self.wait.until(EC.visibility_of_element_located(locator.CS_MESSAGE_FORM))
    #         assert m, "테스트 실패: 메시지창 보이지 않음"
    #         self.driver.switch_to.default_content()
    #         x = self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'textarea[placeholder="메시지를 입력하세요..."]')))
    #         input_value = "입력 테스트"
    #         self.driver.execute_script("arguments[0].value = arguments[1];", x, input_value)

    #         # 3. (선택 사항) 입력 후 change 이벤트를 발생시켜 애플리케이션에 값 변경을 알림
    #         self.driver.execute_script("arguments[0].dispatchEvent(new Event('change'));", x)
    #         x.send_keys(Keys.TAB)
    #         x.send_keys(Keys.ENTER)
    
    #     except Exception as e:
    #         print("테스트 실패!")
    #         raise e
       
class TestAccountInfoSettings():
    # 테스트페이지: https://qaproject.elice.io/ai-helpy-chat
    @pytest.fixture(autouse="True")
    def setup(self, driver_browser): 
        self.driver = driver_browser 
        self.wait = WebDriverWait(self.driver, 15)
        self.actions = ActionChains(self.driver)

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

    def account_tabs_set(self):
        test_url = "https://accounts.elice.io/"
        new_accout_page = set(self.driver.window_handles)
        self.original_window = self.driver.current_window_handle
        
        self.wait.until(EC.presence_of_element_located(locator.PROFILE_BTN)).click()
        self.wait.until(EC.element_to_be_clickable(locator.ACCOUNT_MGMT)).click()
        self.wait.until(EC.new_window_is_opened(new_accout_page))
        all_tabs = self.driver.window_handles
        new_tab = [w for w in all_tabs if w != self.original_window][0]
        self.driver.switch_to.window(new_tab)
        self.wait.until(EC.url_contains(test_url))
        time.sleep(0.1)

    # TC-021
    def test_account_mgmt_page(self):
        test_url = "https://accounts.elice.io/"
        self.account_tabs_set()
        try:
            assert test_url in self.driver.current_url, "❌ 페이지 검증 실패"
            
            self.driver.switch_to.window(self.original_window)
            self.driver.find_element(By.TAG_NAME, "body").click()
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
        self.account_tabs_set()
        try:
            header_elements = self.wait.until(EC.presence_of_all_elements_located(SECTION_HEADERS))
            actual_headers = [e.text.strip() for e in header_elements if e.text.strip()]
            assert all(s in actual_headers for s in EXPECTED_LIST), "일부 섹션 누락"
        except TimeoutException:
            raise AssertionError ("목록 로딩 시간 초과")
        finally:
            self.driver.close()
            self.driver.switch_to.window(self.original_window)
            self.driver.find_element(By.TAG_NAME, "body").click()
    

    # TC-023
    def test_account_mgmt_page_org(self):
        self.account_tabs_set()
        
        self.wait.until(EC.presence_of_element_located(locator.ACCOUNT_ORG_BTN)).click()
        EXPECTED_LIST = [
            "내 기관",
            "헬프 센터",
        ]
        SECTION_HEADERS = (By.XPATH, "//h2")
        try:
            header_elements = self.wait.until(EC.presence_of_all_elements_located(SECTION_HEADERS))
            actual_headers = [e.text.strip() for e in header_elements if e.text.strip()]
            assert all(s in actual_headers for s in EXPECTED_LIST), "일부 섹션 누락"
        except TimeoutException:
            raise AssertionError ("목록 로딩 시간 초과")
        finally:
            self.driver.close()
            self.driver.switch_to.window(self.original_window)
            self.driver.find_element(By.TAG_NAME, "body").click()
    
    # TC-024
    def test_verify_all_basic_info_texts(self):
        self.account_tabs_set()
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
            elements = self.wait.until(
                EC.presence_of_all_elements_located(ALL_TEXT_LOCATOR)
            )
            actual_texts = [
                element.text.strip() for element in elements 
                if element.text.strip() and element.text.strip() != '미인증'
            ]
            assert all(info in actual_texts for info in EXPECTED_BASIC_INFO), "테스트 실패"
                
        except TimeoutException:
            raise AssertionError("❌ 기본 정보 섹션 로딩 시간 초과.")
        
        finally:
            self.driver.close()
            self.driver.switch_to.window(self.original_window)
            self.driver.find_element(By.TAG_NAME, "body").click()
    
    def clear_and_type(self, element, text):

        element.click()
        for a in range(10):
            element.send_keys(Keys.BACKSPACE)
        element.send_keys(text)
        
    # TC-025
    def test_name_info_edit_to_other_name(self):
        self.account_tabs_set()
        all_btn = self.driver.find_elements(By.CSS_SELECTOR, "[data-testid='EditOutlinedIcon']")

        try:
            if not all_btn:
                pytest.fail("이름 수정 버튼이 보이지 않습니다.")
            name_button = all_btn[0]
            name_button.click()

            name_input = self.wait.until(EC.element_to_be_clickable((By.NAME, "fullname")))
            self.clear_and_type(name_input, "김토끼")

            self.wait.until(EC.element_to_be_clickable((By.ID, ":r6:"))).click()

            edited_name = self.wait.until(
                EC.text_to_be_present_in_element((By.XPATH, "//p[text()='김토끼']"), "김토끼")
            )
            assert edited_name, "테스트 실패: 이름이 '김토끼'로 수정되지 않음"

            name_button = self.wait.until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, "[data-testid='EditOutlinedIcon']"))
            )
            name_button.click()
            name_input = self.wait.until(EC.element_to_be_clickable((By.NAME, "fullname")))
            self.clear_and_type(name_input, "team1a")
            name_input.send_keys(Keys.ENTER)

        except Exception as e:
            print(f"테스트 실패: {e}")
            pytest.fail("이름 수정 테스트 중 예외 발생")
    
    # TC-026
    def test_name_info_edit_cancel(self):
        self.account_tabs_set()
        all_btn = self.driver.find_elements(By.CSS_SELECTOR, "[data-testid='EditOutlinedIcon']")
        try:
            if len(all_btn) > 0:
                name_button = all_btn[0]
                name_button.click()
            else:
                print("이름 수정 버튼이 보이지 않습니다.")
            
            self.wait.until(EC.element_to_be_clickable((By.NAME, "fullname")))
            self.wait.until(EC.presence_of_element_located((By.XPATH, "//button[text()='취소']"))).click()
            original_name = self.wait.until(EC.text_to_be_present_in_element((By.XPATH, "//p[text()='team1a']"), "team1a"))
            assert original_name is True, "테스트 실패: 취소되지 않음"
            
        except Exception as e:
            pytest.fail(f"동작을 정상적으로 실행하지 않음 {e}")
    
    # TC-027
    def test_email_info_edit_cancel(self):
        self.account_tabs_set()
        all_btn = self.driver.find_elements(By.CSS_SELECTOR, "[data-testid='EditOutlinedIcon']")
        try:
            if len(all_btn) > 0:
                name_button = all_btn[1]
                name_button.click()
            else:
                print("이메일 수정 버튼이 보이지 않습니다.")
            
            self.wait.until(EC.element_to_be_clickable((By.NAME, "to")))
            self.wait.until(EC.presence_of_element_located((By.XPATH, "//button[text()='취소']"))).click()
            original_email = self.wait.until(EC.text_to_be_present_in_element((By.XPATH, "//p[text()='team1@elice.com']"), "team1@elice.com"))
            assert original_email is True, "테스트 실패: 취소되지 않음"
            
        except Exception as e:
            pytest.fail(f"동작을 정상적으로 실행하지 않음 {e}")
    
    def test_phone_number_info_edit_cancel(self):
        self.account_tabs_set()
        all_btn = self.driver.find_elements(By.CSS_SELECTOR, "[data-testid='EditOutlinedIcon']")
        try:
            if len(all_btn) > 0:
                name_button = all_btn[2]
                name_button.click()
            else:
                print("이메일 수정 버튼이 보이지 않습니다.")
            
            self.wait.until(EC.element_to_be_clickable((By.NAME, "to")))
            self.wait.until(EC.presence_of_element_located((By.XPATH, "//button[text()='취소']"))).click()
            original_email = self.wait.until(EC.text_to_be_present_in_element((By.XPATH, "//p[text()='휴대폰 번호를 등록해주세요.']"), "휴대폰 번호를 등록해주세요."))
            assert original_email is True, "테스트 실패: 취소되지 않음"
            
        except Exception as e:
            pytest.fail(f"동작을 정상적으로 실행하지 않음 {e}")

    def test_pw_info_edit_cancel(self):
        self.account_tabs_set()
        all_btn = self.driver.find_elements(By.CSS_SELECTOR, "[data-testid='EditOutlinedIcon']")
        try:
            if len(all_btn) > 0:
                name_button = all_btn[3]
                name_button.click()
            else:
                print("이메일 수정 버튼이 보이지 않습니다.")
            
            self.wait.until(EC.element_to_be_clickable((By.NAME, "password")))
            self.wait.until(EC.presence_of_element_located((By.XPATH, "//button[text()='취소']"))).click()
            original_email = self.wait.until(EC.text_to_be_present_in_element((By.XPATH, "//p[text()='********']"), "********"))
            assert original_email is True, "테스트 실패: 취소되지 않음"
            
        except Exception as e:
            pytest.fail(f"동작을 정상적으로 실행하지 않음")
    
    # # TC-031
    # def test_phone_verification_modal(self):
    #     self.account_tabs_set()
    #     btn = self.wait.until(EC.element_to_be_clickable((By.XPATH, "//button[text()='휴대폰 인증']")))
    #     self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", btn)
    #     btn.click()

    #     iframe = (By.ID, "ch-plugin-script_iframe")
    #     try:
    #         modal_iframe = self.wait.until(EC.visibility_of_element_located(iframe))
    #         assert modal_iframe.is_displayed() is True, "테스트 실패: 모달 창 팝업되지 않음"
    #         self.driver.switch_to.frame(modal_iframe)
            
    #         close_btn_locator = (By.CLASS_NAME, "imp-close")
    #         close_btn = self.wait.until(EC.element_to_be_clickable(close_btn_locator))
    #         self.driver.execute_script("arguments[0].click();", close_btn)
    #         self.driver.switch_to.default_content()
    #         self.wait.until(EC.invisibility_of_element_located(iframe))
        
    #     except Exception as e:
    #         print(f"테스트 실패: 오류 발생{e}")
    #         raise e
        
    #     finally:
    #         self.driver.switch_to.default_content()
    #         pass

    # TC - 032
    def test_digital_certificate_pop_up(self):
        self.account_tabs_set()
        main_window_handle = self.driver.window_handles
        btn = self.wait.until(EC.element_to_be_clickable((By.XPATH, "//button[text()='공동인증서 인증']")))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'})", btn)
        btn.click()

        try:
            self.wait.until(EC.new_window_is_opened(main_window_handle))
            all_handles = self.driver.window_handles
            new_tab = [h for h in all_handles if h not in main_window_handle][0]
            self.driver.switch_to.window(new_tab)
            assert "nice" in self.driver.current_url, "테스트 실패: 인증창을 불러오지 못했습니다."
            try:
                self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "a.btnCancel[href*='close']"))).click()
            except:
                self.wait.until(EC.element_to_be_clickable((By.XPATH, "//a[text()='닫기']"))).click()
            self.wait.until(EC.number_of_windows_to_be(len(all_handles) - 1))

        except Exception as e:
            print(f"테스트 실패: 오류발생{e}")
        
    
    # TC-033
    def test_account_link_other_apps_list(self):
        self.account_tabs_set()

        # 1. 로케이터(튜플 형태)만 정의합니다. (요소를 찾지 않습니다.)
        APP_LIST_LOCATOR = (By.CSS_SELECTOR, ".MuiBox-root li[class*='css-']")
        elements = self.wait.until(EC.presence_of_all_elements_located(APP_LIST_LOCATOR))
        assert len(elements) > 0, "테스트 실패: 연결 가능한 앱 목록을 찾지 못했습니다."
        
        for e in elements:
            text = e.text
            assert "연결하기" or "Connect" in text, f"테스트 실패: 항목 '{text}'에서 '연결하기' 텍스트를 찾을 수 없습니다."
    
    def _click_and_verify_popup(self, service_name):
        original_windows = self.driver.window_handles
        
        li_locator = (By.XPATH, f"//p[text()='{service_name}']/ancestor::li[1]")
        
        li_element = self.wait.until(EC.presence_of_element_located(li_locator))
        BUTTON_LOCATOR = ".//button[contains(text(), '연결하기')]"
        try:
            connect_button = li_element.find_element(By.XPATH, BUTTON_LOCATOR)
            connect_button.click()
            self.wait.until(EC.number_of_windows_to_be(len(original_windows) + 1))
            
            new_windows = self.driver.window_handles
            assert len(new_windows) > len(original_windows), f"테스트 실패: '{service_name}' 클릭 후 새 창이 열리지 않았습니다."
    
            new_popup_handle = [w for w in new_windows if w not in original_windows][0]
            self.driver.switch_to.window(new_popup_handle)

            self.driver.close() # 새 창 닫기
            self.driver.switch_to.window(original_windows[0])
        except Exception as e:
            assert False, f"테스트 실패"
    

    def test_link_kakao_app(self):
        self.account_tabs_set()
        self._click_and_verify_popup("카카오")

    def test_link_naver_app(self):
        self.account_tabs_set()
        self._click_and_verify_popup("네이버")
    
    def test_link_google_app(self):
        self.account_tabs_set()
        self._click_and_verify_popup("구글")
   
    def test_link_apple_app(self):
        self.account_tabs_set()
        self._click_and_verify_popup("애플")
      
    def test_link_github_app(self):
        self.account_tabs_set()
        self._click_and_verify_popup("깃허브")
    
    def test_link_facebook_app(self):
        self.account_tabs_set()
        self._click_and_verify_popup("페이스북")
  
    def test_link_walespace_app(self):
        self.account_tabs_set()
        self._click_and_verify_popup("웨일스페이스")

    def test_link_microsoft_app(self):
        self.account_tabs_set()
        self._click_and_verify_popup("마이크로소프트")
    
    def switch_to_new_tab_and_verify(self, original_window_handles, expected_url_part, error_msg):
        self.wait.until(EC.new_window_is_opened(original_window_handles))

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
        self.account_tabs_set()
        original_window_handles = self.driver.window_handles
        try:
            self.wait.until(EC.presence_of_element_located(locator.ACCOUNT_ORG_BTN)).click()
            self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "a[href*='qaproject']"))).click()
            self.switch_to_new_tab_and_verify(
                original_window_handles,
                "qaproject",
                "테스트 실패: 사이트 정보가 다릅니다."
            )
        except Exception as e:
            print(f"테스트 실패: 오류 발생{e}")
            raise e
    
    # TC-053
    def test_org_help_center_page_open(self):
        self.account_tabs_set()
        original_window_handles = self.driver.window_handles
        try:
            self.wait.until(EC.presence_of_element_located(locator.ACCOUNT_ORG_BTN)).click()
            self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "a[href*='helpcenter']"))).click()
            self.switch_to_new_tab_and_verify(
                original_window_handles,
                "helpcenter",
                "테스트 실패: 사이트 정보가 다릅니다."
            )
        except Exception as e:
            print(f"테스트 실패: 오류 발생{e}")
            raise e
    
   
   # TC-041
    def test_promotion_toggle(self):
        self.account_tabs_set()
        try:
            off = self.wait.until(EC.presence_of_element_located(locator.PROMOTION_BTN_OFF))
            self.driver.execute_script("arguments[0].scrollIntoView(true);", off)
            self.driver.execute_script("arguments[0].click();", off)
            self.wait.until(EC.text_to_be_present_in_element_attribute(locator.PROMOTION_BTN_ON, "value", "true"))
            on = self.wait.until(EC.presence_of_element_located(locator.PROMOTION_BTN_ON))
            on.click()
            self.wait.until(EC.text_to_be_present_in_element_attribute(locator.PROMOTION_BTN_OFF, "value", "false"))
        except Exception as e:
            print(f"테스트 실패: 오류 발생{e}")
            raise e

    def select_language_preference(self, language):
        language_btn = self.wait.until(EC.element_to_be_clickable(locator.LANGUAGE_PREFERENCE_BTN))
        self.driver.execute_script("arguments[0].scrollIntoView(true);", language_btn)
        language_btn.click()
        changed_lang = self.wait.until(EC.presence_of_element_located(language))
        changed_lang.click()
        assert changed_lang, "언어 선택 실패"
        self.wait.until(EC.element_to_be_clickable(locator.LANGUAGE_PREFERENCE_BTN)).click()
        self.wait.until(EC.element_to_be_clickable(locator.LANGUAGE_PREFERENCE_KR)).click()
        self.wait.until(EC.text_to_be_present_in_element(locator.LANGUAGE_PREFERENCE_KR, "한국어 - 한국어(대한민국)"))
        
    def test_set_language_preference_to_kr(self):
        self.account_tabs_set()
        try:
            self.select_language_preference(locator.LANGUAGE_PREFERENCE_KR)
        except Exception as e:
            print(f"테스트 실패: 오류 발생{e}")
            raise e
    
    def test_set_language_preference_to_eng(self):
        self.account_tabs_set()
        try:
            self.select_language_preference(locator.LANGUAGE_PREFERENCE_ENG)
        except Exception as e:
            print(f"테스트 실패: 오류 발생{e}")
            raise e
    
    def test_set_language_preference_to_th(self):
        self.account_tabs_set()
        try:
            self.select_language_preference(locator.LANGUAGE_PREFERENCE_TH)
        except Exception as e:
            print(f"테스트 실패: 오류 발생{e}")
            raise e
    
    def test_set_language_preference_to_jp(self):
        self.account_tabs_set()
        try:
            self.select_language_preference(locator.LANGUAGE_PREFERENCE_JP)
        except Exception as e:
            print(f"테스트 실패: 오류 발생{e}")
            raise e
    
    def test_withdraw_btn(self):
        self.account_tabs_set()
        withdraw_form = self.wait.until(EC.element_to_be_clickable(locator.WITHDRAW_BUTTON))
        self.driver.execute_script("arguments[0].scrollIntoView(true);", withdraw_form)
        withdraw_form.click()
        withdraw = self.wait.until(EC.element_to_be_clickable((By.NAME, "email")))
        assert withdraw, "테스트 실패: 입력 폼 나타나지 않음"
        self.wait.until(EC.element_to_be_clickable((By.XPATH, "//button[text()='취소']"))).click()


class TestAccountLogOut:
    @pytest.fixture(autouse=True) 
    def setup(self, driver_browser): 
        self.driver = driver_browser 
        self.wait = WebDriverWait(self.driver, 15)
        self.actions = ActionChains(self.driver)
        # TC-011
    
    def test_account_logout(self):
        self.wait.until(EC.element_to_be_clickable(locator.PROFILE_BTN)).click()
        self.wait.until(EC.visibility_of_element_located(locator.LOGOUT_BTN))
        self.wait.until(EC.element_to_be_clickable(locator.LOGOUT_BTN)).click()
        time.sleep(5)
        assert "accounts" in self.driver.current_url, "로그아웃 실패"
        
        
        
