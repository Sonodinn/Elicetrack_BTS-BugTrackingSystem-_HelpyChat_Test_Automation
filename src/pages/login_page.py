import os
from dotenv import load_dotenv
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from src.pages.main_page import MainPage
import logging

logger = logging.getLogger('LoginPage')
logger.setLevel(logging.INFO)

CURRENT_FILE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(CURRENT_FILE_DIR, '..', '..', '..'))
ENV_PATH = os.path.join(PROJECT_ROOT, '.env')
class LoginPage:
    def __init__(self, driver, url='https://qaproject.elice.io/ai-helpy-chat'):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.email_Input = (By.NAME, "loginId")
        self.password_Input = (By.NAME, "password")
        self.loginbtn = (By.XPATH, "//button[text()='Login']")
        self.url = url
        print(f"DEBUG: 계산된 .env 경로: {ENV_PATH}")

        if not os.path.exists(ENV_PATH):
            print(f"ERROR: .env 파일이 계산된 경로에 존재하지 않음! 경로 확인 필요.")
            load_dotenv() # 최후의 수단으로 경로 없이 로드 시도
        else:
            load_dotenv(ENV_PATH) # 명시된 경로에서 로드
        self.admin_email = os.environ.get("admin_email")
        self.admin_pw = os.environ.get("admin_pw")
        self.admin_email2 = os.environ.get("admin_email2")
        self.admin_pw2 = os.environ.get("admin_pw2")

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
        return MainPage(self.driver)

