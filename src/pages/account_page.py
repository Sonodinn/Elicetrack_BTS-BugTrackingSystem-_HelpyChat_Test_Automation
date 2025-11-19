from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from src.utils import locator
from selenium.webdriver import ActionChains
from selenium.common.exceptions import TimeoutException , StaleElementReferenceException
from src.pages.base_page import BasePage

class AccountPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    def open_profile_menu(self):
        try:
            self.click_stale_safe(locator.PROFILE_BTN)
        except Exception as e:
            raise Exception(f"버튼 클릭 실패 {e}")
    
    def start_lang_test_set(self, lang, test_credit, test: str):
        self.open_profile_menu()
        
        self.wait_presence(locator.LANGUAGES_BTN)
        self.click_stale_safe(locator.LANGUAGES_BTN)
        
        self.wait.until(EC.presence_of_element_located(lang))
        self.click_stale_safe(lang)
        
        self.wait.until(EC.text_to_be_present_in_element(test_credit, test))
    
    def reset_lang_to_kr(self):
        try:
            self.open_profile_menu()

            self.wait_presence(locator.LANGUAGES_BTN)

            self.click_stale_safe(locator.LANGUAGES_BTN)

            self.wait_presence(locator.LANGUAGES_KR)

            self.click_stale_safe(locator.LANGUAGES_KR)
 
            self.wait_text_in_element(locator.CREDIT_BTN_KR, "크레딧")
        
        except Exception as e:
            print(f"❌언어 초기화 실패")
            raise e
    
    def clear_and_type(self, element, text):
        element.click()
        for a in range(10):
            element.send_keys(Keys.BACKSPACE)
        element.send_keys(text)

    def check_cs_tab_status(self, tab_locator):
        self.click_stale_safe(tab_locator)
    
    def get_account_management_headers(self, header_locator):
        return self.get_stale_safe_texts(header_locator)
    
    def _click_and_verify_popup(self, service_name):
        
        original_windows = self.driver.window_handles
        
        li_locator = (By.XPATH, f"//p[text()='{service_name}']/ancestor::li[1]")
        li_element = self.wait_presence(li_locator)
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
        
    def select_language_preference(self, language):
        try:
            lang_prefer = self.wait.until(EC.presence_of_element_located(locator.LANGUAGE_PREFERENCE_BTN))
            self.driver.execute_script("arguments[0].scrollIntoView(true);", lang_prefer)
            self.click_stale_safe(locator.LANGUAGE_PREFERENCE_BTN)
            self.click_stale_safe(language)
            self.click_stale_safe(locator.LANGUAGE_PREFERENCE_BTN)
            self.click_stale_safe(locator.LANGUAGE_PREFERENCE_KR)
            self.wait.until(EC.text_to_be_present_in_element(locator.LANGUAGE_PREFERENCE_KR, "한국어 - 한국어(대한민국)"))
        except Exception as e:
            print(f"테스트 실패: 오류 발생{e}")
            raise e
    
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