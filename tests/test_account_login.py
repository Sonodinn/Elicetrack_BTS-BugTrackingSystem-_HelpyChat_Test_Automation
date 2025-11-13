import pytest
import platform
import time
from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from src.pages.login_page import LoginPage
from src.pages.main_page import MainPage
from src.utils import locator
from selenium.webdriver import ActionChains
from selenium.common.exceptions import TimeoutException
# 테스트페이지: https://qaproject.elice.io/ai-helpy-chat

class TestLoginPageCheck:
    skip_test = True
    
    @pytest.fixture(autouse=True) 
    def setup(self, driver_browser): 
        self.driver = driver_browser 
        self.wait = WebDriverWait(self.driver, 15)
        self.actions = ActionChains(self.driver)
        self.driver.get("https://accounts.elice.io/accounts/")
    def test_login_page_info(self):
        try:
            assert self.wait.until(EC.presence_of_element_located(locator.LOGIN_LOGO_IMG)), "❌ 로고 이미지가 없습니다."
            assert self.wait.until(EC.presence_of_element_located(locator.LOGIN_EMAIL_FORM)), "❌ 이메일 입력창이 없습니다."
            assert self.wait.until(EC.presence_of_element_located(locator.LOGIN_PW_FORM)), "❌ 비밀번호 입력창이 없습니다."
            assert self.wait.until(EC.presence_of_element_located(locator.LOGIN_BTN)), "❌ 로그인 버튼이 없습니다."
            assert self.wait.until(EC.presence_of_element_located(locator.LOGIN_KAKAO)), "❌ 카카오 로그인 버튼이 없습니다."
            assert self.wait.until(EC.presence_of_element_located(locator.LOGIN_SHOW_MORE)), "❌ '더보기' 버튼이 없습니다."
        except Exception as e:
            print(f"오류 발생{e}")
    
        
    def test_create_account_with_kakao_page(self):
        main_window_handle = self.driver.current_window_handle
        new_tab = None # 새로 열린 팝업 창의 핸들을 저장할 변수

        try:
            # 1. 회원가입 링크 클릭 및 URL 확인
            e1 = self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "a[href*='accounts/signup']"))).click()
            self.wait.until(EC.url_contains("signup"))
            
            # Kakao 버튼 클릭 전, 현재 열려있는 창 핸들 목록을 저장합니다.
            initial_handles = self.driver.window_handles 

            # 2. 카카오 버튼 클릭 (팝업 창 생성 유발)
            e2 = self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[aria-label='Kakao']"))).click()

            # 3. 새 창이 열릴 때까지 기다립니다.
            self.wait.until(EC.new_window_is_opened(initial_handles))
            
            # 4. 새로 열린 창 핸들을 찾습니다.
            all_handles = self.driver.window_handles
            
            # 메인 핸들 목록에 없던 핸들을 찾습니다. (팝업 창 핸들)
            # ⚠️ [0] 인덱스 접근 시 리스트가 비어있을 수 있으므로 예외 처리가 필요합니다.
            new_handles = [h for h in all_handles if h not in initial_handles]
            
            if new_handles:
                new_tab = new_handles[0]
                # 5. 팝업 창으로 포커스를 전환합니다.
                self.driver.switch_to.window(new_tab)
                
                # 6. 연동 페이지 URL 확인 (팝업 창에서 실행)
                # 팝업 창으로 전환이 성공했다면 이 assert가 실행됩니다.
                assert "kakao" in self.driver.current_url, "❌테스트 실패: 연동 페이지를 불러오지 못했습니다."
            else:
                pytest.fail("❌테스트 실패: 카카오 팝업 창 핸들을 찾지 못했습니다.")

        except Exception as e:
            # 7. try 블록 내에서 어떤 예외가 발생하더라도 테스트 실패로 처리
            pytest.fail(f"❌테스트 실패: 오류발생 {e}")

        finally:
            # 8. 어떤 경우에도 팝업 창을 닫고 메인 창으로 돌아옵니다.
            
            # 팝업 창 핸들을 얻었고, 현재 포커스가 팝업 창일 경우 팝업을 닫습니다.
            if new_tab and self.driver.current_window_handle == new_tab:
                self.driver.close()
                
            # 메인 창으로 포커스를 복귀합니다. (이 과정은 항상 안전하게 실행되어야 합니다.)
            self.driver.switch_to.window(main_window_handle)

    def test_create_account_with_email_page(self):
    
        try:
            self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "a[href*='accounts/signup']"))).click()
            self.wait.until(EC.url_contains("signup"))
        
            self.wait.until(EC.element_to_be_clickable((By.XPATH, "//button[text()='Create account with email']"))).click()
            assert self.wait.until(EC.url_contains("form")), "❌테스트 실패: 이메일 회원가입 폼 페이지로 이동하지 못했습니다."
            
        except Exception as e:
            # 3. 1 또는 2단계 중 오류 발생 시 여기서 처리
            # EC.url_contains 실패는 TimeoutException을 발생시키며, 이 역시 여기서 잡힙니다.
            pytest.fail(f"❌테스트 실패: 예상치 못한 오류 발생 또는 요소 찾기 실패: {e}")

class TestAccountFunctions:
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
    
    # TC-010
    # def test_cs_tab_check(self):
    #     try:
    #         self.wait.until(EC.element_to_be_clickable(locator.PROFILE_BTN)).click()

    #         cs_button = self.wait.until(EC.element_to_be_clickable(locator.CS_BTN))
    #         self.driver.execute_script("arguments[0].click();", cs_button)  
    #         # try:
    #         #     cs_button.click()
    #         # except Exception:
                
    #         iframe = self.wait.until(EC.visibility_of_element_located(locator.CS_CONTAINER))  
    #         self.driver.switch_to.frame(iframe)
    #         card = self.wait.until(EC.visibility_of_element_located(locator.CS_CARD))
    #         assert card.is_displayed(), "CS 카드가 보이지 않습니다."
    #         self.driver.find_element(By.TAG_NAME, "body").click()
    #         # a = self.wait.until(EC.visibility_of_element_located(By.CLASS_NAME, "MuiInputBase-input")).click
    #         # a.send_keys(Keys.TAB)
    #         # a.send_keys(Keys.ENTER)
            
    #     except Exception as e:
    #         print("테스트 실패!")
    #         raise e
        
class TestAccountInfoSettings():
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
                    print(f"Teardown: URL에 'account'가 포함된 창({handle})을 닫았습니다.")
            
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

    # TC-021,TC-022
    def test_account_mgmt_page(self):
        test_url = "https://accounts.elice.io/"
        self.account_tabs_set()
        try:
            
            assert test_url in self.driver.current_url, "❌ 페이지 검증 실패"
            self.driver.close()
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
    
    # TC-023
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
        time.sleep(2)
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
        # 1. 기대하는 모든 필수 텍스트 정의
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
        key = Keys.COMMAND if platform.system() == "Darwin" else Keys.CONTROL

        element.click()
        element.send_keys(key, "a")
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
            self.clear_and_type(name_input, "석시윤")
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
            original_name = self.wait.until(EC.text_to_be_present_in_element((By.XPATH, "//p[text()='석시윤']"), "석시윤"))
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
    
    # TC-031
    def test_phone_verification_modal(self):
        self.account_tabs_set()
        btn = self.wait.until(EC.element_to_be_clickable((By.XPATH, "//button[text()='휴대폰 인증']")))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", btn)
        btn.click()

        iframe = (By.XPATH, "//iframe[contains(@src, 'danal')]")
        try:
            modal_iframe = self.wait.until(EC.visibility_of_element_located(iframe))
            assert modal_iframe.is_displayed() is True, "테스트 실패: 모달 창 팝업되지 않음"
            self.driver.switch_to.frame(modal_iframe)
            close_btn_locator = (By.CLASS_NAME, "imp-close")
            close_btn = self.wait.until(EC.element_to_be_clickable(close_btn_locator))
            close_btn.click()
        
        except Exception as e:
            print(f"테스트 실패: 오류 발생{e}")
        
        finally:
            self.driver.switch_to.default_content()
            pass

    # TC - 032
    def test_digital_certificate_pop_up(self):
        self.account_tabs_set()
        main_window_handle = self.driver.current_window_handle
        btn = self.wait.until(EC.element_to_be_clickable((By.XPATH, "//button[text()='공동인증서 인증']")))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'})", btn)
        btn.click()

        try:
            self.wait.until(EC.new_window_is_opened(main_window_handle))
            all_handles = self.driver.window_handles
            new_tab = [h for h in all_handles if h != main_window_handle][0]
            self.driver.switch_to.window(new_tab)
            assert "nice" in self.driver.current_url, "테스트 실패: 인증창을 불러오지 못했습니다."
            self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "a[href*='nice']"))).click()

        except Exception as e:
            print(f"테스트 실패: 오류발생{e}")
        
        finally:
            self.driver.switch_to.default_content()
            pass
    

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
        
        
        
