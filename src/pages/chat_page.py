from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.action_chains import ActionChains
from src.utils import locator
import time

class ChatPage:
    def __init__(self, driver_browser):
        self.driver = driver_browser
        self.wait = WebDriverWait(driver_browser, 10)

    def chatplus_plus_btn_click(self, driver_browser):
        WebDriverWait(driver_browser, 10).until(
            EC.element_to_be_clickable((locator.PLUS_BTN))
        ).click()

    def chatplus_x_btn_click(self, driver_browser):
        plusHoverBtn = WebDriverWait(driver_browser, 10).until(
            EC.presence_of_element_located((By.CLASS_NAME, "css-1b181kx"))
        )
        # 3. ActionChains 객체 생성
        actions = ActionChains(driver_browser)
        # 4. 대상 요소로 마우스 이동 (마우스 오버)
        actions.move_to_element(plusHoverBtn).perform()
                
        # 5. 마우스 오버 후 나타나는 숨겨진 요소 찾기 및 상호작용
        # 예시: sub_menu 라는 id를 가진 요소가 나타난다고 가정
        
        WebDriverWait(driver_browser, 10).until(
            EC.element_to_be_clickable((locator.HIDDEN_X_BTN))
        ).click()

    def chatplus_submit_btn_click(self, driver_browser):
        WebDriverWait(driver_browser, 10).until(
            EC.element_to_be_clickable((locator.CHAT_SEND_BTN))
        ).click()
        time.sleep(1)