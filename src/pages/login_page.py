import os
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from src.pages.main_page import MainPage
from selenium.common.exceptions import TimeoutException

class LoginPage:
    def __init__(self, driver, url='https://qaproject.elice.io/ai-helpy-chat'):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.email_Input = (By.NAME, "loginId")
        self.password_Input = (By.NAME, "password")
        self.loginbtn = (By.XPATH, "//button[text()='Login']")
        self.url = url

        self.admin_email = os.environ.get("admin_email")
        self.admin_pw = os.environ.get("admin_pw")
        self.admin_email2 = os.environ.get("admin_email2")
        self.admin_pw2 = os.environ.get("admin_pw2")
        print(f"DEBUG: admin_email (Docker 주입값) 로드 결과: {self.admin_email}")
    def navigate_to_login(self):
        self.driver.get(self.url)

        self.wait.until(
            EC.presence_of_element_located(self.email_Input)
        )
    
    def login(self):
        self.navigate_to_login()

        self.wait.until(EC.presence_of_element_located(self.email_Input)).send_keys(self.admin_email)
        # 이메일 입력폼이 나올때까지 기다렸다가, 관리자 아이디 입력
        self.wait.until(EC.presence_of_element_located(self.password_Input)).send_keys(self.admin_pw)
        # 패스워드 입력폼이 나올때까지 기다렸다가, 관리자 패스워드 입력
        self.wait.until(EC.element_to_be_clickable(self.loginbtn)).click()
        # 로그인 버튼 클릭
        try:
            # 에러 메시지 Locator (예: '로그인 정보가 일치하지 않습니다' 같은 메시지)
            error_element = WebDriverWait(self.driver, 5).until( 
                EC.presence_of_element_located(locator.ERROR_MESSAGE_LOCATOR) 
            )
            error_text = error_element.text
            print(f"ERROR: 로그인 실패 메시지 확인됨: {error_text}")
            
            # 여기서 AssertionError를 발생시켜 픽스쳐가 실패하도록 유도합니다.
            raise AssertionError(f"❌ 로그인 실패: 유효하지 않은 자격 증명 (메시지: {error_text})")
            
        except TimeoutException:
            # 5초 동안 에러 메시지가 뜨지 않았다면, 로그인에 성공했거나 페이지 전환 중이라고 가정합니다.
            print("DEBUG: 로그인 실패 메시지 확인 안 됨. 페이지 전환 진행 중...")
            pass # 에러가 없었으므로 MainPage를 반환합니다.
        
        return MainPage(self.driver)
