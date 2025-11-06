from selenium.webdriver.common.by import By

class login_Page:
    def __init__(self, driver):
        self.driver = driver

        self.email_Input = (By.NAME, "loginId")
        self.password_Input = (By.NAME, "password")
        self.loginbtn = (By.XPATH, "//button[text()='Login']")

    def enter_email(self, email):
        self.driver.find_element(*self.email_Input).send_keys(email)

    def enter_password(self, password):
        self.driver.find_element(*self.password_Input).send_keys(password)
        
    def click_login_btn(self):
        self.driver.find_element(*self.loginbtn).click()
    
    def login(self, email, password):
        self.enter_email(email)
        self.enter_password(password)
        self.click_login_btn()