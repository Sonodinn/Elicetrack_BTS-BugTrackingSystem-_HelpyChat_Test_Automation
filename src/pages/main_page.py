from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from src.utils import locator


class MainPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 30)
    
    def page_load(self):
        try:
            self.wait.until(EC.presence_of_element_located(locator.PROFILE_BTN))
            return True
        
        except Exception as e:
            ### 타임아웃 발생 시
            print(f"메인 페이지 로드 실패 (Timeout): {e}")
            return False
