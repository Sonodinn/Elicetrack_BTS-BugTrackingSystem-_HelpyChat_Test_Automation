from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class LoginPage:

    admin_id = "team1@elice.com"
    admin_pw = "team1elice!@"

    def __init__(self, driver, url="https://qaproject.elice.io/ai-helpy-chat"):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.url = url
        self.email_input = (By.NAME, "loginId")
        self.password_input = (By.NAME, "password")
        self.login_btn = (By.CSS_SELECTOR, "button[type='submit']")

    def navigate_to_login(self):
        self.driver.get(self.url)
        self.wait.until(EC.presence_of_element_located(self.email_input))

    def login(self):
        self.navigate_to_login()
        self.wait.until(EC.presence_of_element_located(self.email_input)).send_keys(self.admin_id)
        self.wait.until(EC.presence_of_element_located(self.password_input)).send_keys(self.admin_pw)
        self.wait.until(EC.element_to_be_clickable(self.login_btn)).click()
