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

    def new_chat_btn_click(self):
        self.wait.until(
            EC.element_to_be_clickable((locator.NEWCHAT_BTN))
        ).click()

    # plus 버튼 클릭
    def chatplus_plus_btn_click(self):
        self.wait.until(EC.element_to_be_clickable((locator.PLUS_BTN))).click()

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
            EC.element_to_be_clickable((locator.CHAT_TEXTAREA))
        )
        textarea.send_keys(text)
        self.chatplus_submit_btn_click()

    # 선택된 메뉴 X 버튼 눌러 취소 동작
    def chatplus_x_btn_click(self):
        plusHoverBtn = self.wait.until(
            EC.presence_of_element_located((By.CLASS_NAME, "css-1b181kx"))
        )
        ActionChains(self.driver).move_to_element(plusHoverBtn).perform()
        self.wait.until(EC.element_to_be_clickable((locator.HIDDEN_X_BTN))).click()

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
    
    # 파일 업로드 input 찾기, 숨겨져 있으면 노출
    def get_visible_file_input(self):
        selectors = ["#attachments input[type='file']", "input[type='file']"]

        file_input = None
        for sel in selectors:
            try:
                file_input = self.wait.until(
                    EC.presence_of_element_located((By.CSS_SELECTOR, sel))
                )
                break
            except Exception:
                continue

        if file_input and not file_input.is_displayed():
            self.driver.execute_script(
                "arguments[0].style.display='block'; "
                "arguments[0].style.visibility='visible'; "
                "arguments[0].style.opacity=1;",
                file_input
            )
        return file_input

    # 업로드 실패 케이스
    def wait_error_toast(self):
        try:
            el = self.wait.until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "li[data-sonner-toast][data-type='error']"))
            )
            return el.text.strip()
        except:
            return None

    # 업로드 성공 시, 이름 가져오기
    def get_uploaded_file_element(self, file_name):
        selector = "#attachments .relative span.truncate"
        try:
            self.wait.until(
                EC.text_to_be_present_in_element((By.CSS_SELECTOR, selector), file_name)
            )
            el = self.driver.find_element(By.CSS_SELECTOR, selector)
            return el
        except:
            return None
        
