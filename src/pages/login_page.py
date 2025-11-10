from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from src.pages.main_page import MainPage
class LoginPage:
    admin_email = "team1@elice.com"
    admin_pw = "team1elice!@"
    personal_id = "srgr25@naver.com"
    personal_pw = "qa11223344@"
    
    def __init__(self, driver, url='https://qaproject.elice.io/ai-helpy-chat'):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.email_Input = (By.NAME, "loginId")
        self.password_Input = (By.NAME, "password")
        self.loginbtn = (By.XPATH, "//button[text()='Login']")
        self.url = url
    
    def navigate_to_login(self):
        self.driver.get(self.url)

        self.wait.until(
            EC.presence_of_element_located(self.email_Input)
        )
    
    def login(self):
        self.navigate_to_login()

        self.wait.until(EC.presence_of_element_located(self.email_Input)).send_keys(self.personal_id)
        # 이메일 입력폼이 나올때까지 기다렸다가, 관리자 아이디 입력
        self.wait.until(EC.presence_of_element_located(self.password_Input)).send_keys(self.personal_pw)
        # 패스워드 입력폼이 나올때까지 기다렸다가, 관리자 패스워드 입력
        self.wait.until(EC.element_to_be_clickable(self.loginbtn)).click()
        # 로그인 버튼 클릭
        return MainPage(self.driver)

    
# 파이썬 클래스명 권장 - Pascal 케이스. 안에 들어가는 함수,변수명 snake
# 로그인 버튼 submit (제출 전용 버튼)으로 바꾸기
# #메소드를 만드는건 공통 기능을 만드는 것이다.  로그인 메소드에 다 적기
# 로그인 페이지라는건 인증페이지 
# 네이버 로그인은 입력 속도 감지해서 ㄹ봇도 잡아둠
