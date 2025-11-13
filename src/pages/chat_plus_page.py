from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.action_chains import ActionChains
from src.utils import locator
import time

class ChatPage:
    def __init__(self, driver_browser):
        self.driver = driver_browser
        self.wait = WebDriverWait(driver_browser, 20)

    # plus 버튼 클릭
    def chatplus_plus_btn_click(self):
        self.wait.until(EC.element_to_be_clickable(locator.PLUS_BTN)).click()

    # plus 버튼 > 하위 메뉴 클릭
    def chatplus_plus_menu_click(self, icon_testid: str):
        self.chatplus_plus_btn_click()
        self.wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, f"[data-testid='{icon_testid}']"))
        ).click()

    # 전송 버튼 클릭
    def chatplus_submit_btn_click(self):
        self.wait.until(
            EC.element_to_be_clickable((locator.CHAT_SEND_BTN))
        ).click()

    # 메시지 입력 > 전송 버튼 클릭
    def chatplus_send_message(self, text):
        textarea = self.wait.until(
            EC.element_to_be_clickable(locator.CHAT_TEXTAREA)
        )
        textarea.send_keys(text)
        self.chatplus_submit_btn_click()

    # 선택된 메뉴 X 버튼 눌러 취소 동작
    def chatplus_x_btn_click(self):
        plusHoverBtn = self.wait.until(
            EC.presence_of_element_located((By.CLASS_NAME, "css-1b181kx"))
        )
        ActionChains(self.driver).move_to_element(plusHoverBtn).perform()
        self.wait.until(EC.element_to_be_clickable(locator.HIDDEN_X_BTN)).click()

    # 답변 수신 대기
    def wait_for_answer(self, min_length=10, timeout=30):
        end_time = time.time() + timeout
        while time.time() < end_time:
            # DOM에서 항상 최신 요소 찾기
            answers = self.driver.find_elements(By.CSS_SELECTOR, "[data-step-type='assistant_message']")
            if answers:
                text = answers[-1].text.strip()  # 마지막 메시지 사용
                if len(text) >= min_length:
                    return text
            time.sleep(0.3)
        raise AssertionError("❌ 답변이 완전히 로드되지 않음 (timeout)")
        
