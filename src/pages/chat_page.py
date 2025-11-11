from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.action_chains import ActionChains
from src.utils import locator
import time

class ChatPage:
    def __init__(self, driver_browser):
        self.driver = driver_browser
        self.wait = WebDriverWait(driver_browser, 15)

    def chatplus_plus_btn_click(self):
        self.wait.until(EC.element_to_be_clickable(locator.PLUS_BTN)).click()

    def chatplus_submit_btn_click(self):
        self.wait.until(
            EC.element_to_be_clickable((locator.CHAT_SEND_BTN))
        ).click()

        user_msg = self.wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "[data-step-type='user_message']"))
        )
        assert user_msg.is_displayed(), "❌ 메시지 전송 실패"

        time.sleep(1)

    def chatplus_x_btn_click(self):
        plusHoverBtn = self.wait.until(
            EC.presence_of_element_located((By.CLASS_NAME, "css-1b181kx"))
        )
        ActionChains(self.driver).move_to_element(plusHoverBtn).perform()
        time.sleep(1)

        self.wait.until(EC.element_to_be_clickable(locator.HIDDEN_X_BTN)).click()


    def wait_for_answer(self, min_length=10, timeout=30):
        end_time = time.time() + timeout
        while time.time() < end_time:
            # DOM에서 항상 최신 요소 찾기
            answers = self.driver.find_elements(By.CSS_SELECTOR, "[data-step-type='assistant_message']")
            if answers:
                text = answers[-1].text.strip()  # 마지막 메시지 사용
                if len(text) >= min_length:
                    return text
            time.sleep(1)
        raise AssertionError("❌ 답변이 완전히 로드되지 않음 (timeout)")
    
    def test_chatplus_cancel_btn(self):
        cancel_btn = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//button[text()='취소']"))
        )
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", cancel_btn)
        cancel_btn.click()
        time.sleep(2)
        assert not self.driver.find_elements(By.XPATH, "//button[text()='취소']"), "❌ 취소 버튼 클릭 실패"