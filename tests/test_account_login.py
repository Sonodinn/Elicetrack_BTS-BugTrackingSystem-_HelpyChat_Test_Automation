import pytest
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
        
    # TC-021,TC-022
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
        
        
        
