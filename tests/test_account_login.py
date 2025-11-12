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
        time.sleep(3)
    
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
        time.sleep(3)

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
        element.send_keys(key + "a")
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
#href="/Common/close.cb"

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
        

class TestLoginPageCheck:
    skip_test = True
    
    @pytest.fixture(autouse=True) 
    def setup(self, driver_browser): 
        self.driver = driver_browser 
        self.wait = WebDriverWait(self.driver, 15)
        self.actions = ActionChains(self.driver)
    
    def test_login_page_info(self):

        self.driver.get("https://accounts.elice.io/accounts/")
        try:
            self.wait.until(EC.presence_of_element_located(locator.LOGIN_LOGO_IMG))
            self.wait.until(EC.presence_of_element_located(locator.LOGIN_EMAIL_FORM))
            self.wait.until(EC.presence_of_element_located(locator.LOGIN_PW_FORM))
            self.wait.until(EC.presence_of_element_located(locator.LOGIN_BTN))
            self.wait.until(EC.presence_of_element_located(locator.LOGIN_KAKAO))
            self.wait.until(EC.presence_of_element_located(locator.LOGIN_SHOW_MORE))
        except Exception as e:
            print(f"오류 발생{e}")
        
        self.driver.quit()        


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
        
        
        
