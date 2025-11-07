from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class LoginPage:

    admin_id = "team1@elice.com"
    admin_pw = "team1elice!@"

    def __init__(self, driver, url="https://qaproject.elice.io/ai-helpy-chat"):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)
        self.url = url

        self.id_input = (By.NAME, "loginId")
        self.pw_input = (By.NAME, "password")
        self.login_btn = (By.CSS_SELECTOR, "button[type='submit']")  # 안정적 선택자

    def navigate_to_login(self):
        self.driver.get(self.url)
        self.wait.until(EC.presence_of_element_located(self.id_input))

    def login(self):
        self.navigate_to_login()

        email_field = self.wait.until(EC.presence_of_element_located(self.id_input))
        pw_field = self.wait.until(EC.presence_of_element_located(self.pw_input))

        email_field.clear()  # 입력 전 자동완성 방지
        email_field.send_keys(self.admin_id)

        pw_field.clear()
        pw_field.send_keys(self.admin_pw)

        self.wait.until(EC.element_to_be_clickable(self.login_btn)).click()
