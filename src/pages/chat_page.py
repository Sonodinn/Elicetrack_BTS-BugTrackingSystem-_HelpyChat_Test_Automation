# src/pages/chat_page.py
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from src.pages.base_page import BasePage
import time


class ChatPage(BasePage):

    # ==========================
    #   세션 + 메시지 관련
    # ==========================

    def open_first_session(self):
        wait = WebDriverWait(self.driver, 10)

        # 사이드바 없으면 메뉴 버튼 클릭 (모바일 대응)
        try:
            sidebar = self.driver.find_element(By.CSS_SELECTOR, ".EliceLayoutSidenav-content")
            if not sidebar.is_displayed():
                raise Exception
        except:
            try:
                btn = wait.until(
                    EC.element_to_be_clickable((By.CSS_SELECTOR, "button.MuiIconButton-root"))
                )
                btn.click()
            except:
                pass

        # 세션 리스트 load
        wait.until(EC.presence_of_element_located(
            (By.CSS_SELECTOR, "[data-testid='virtuoso-item-list']")
        ))

        first = wait.until(
            EC.element_to_be_clickable((
                By.CSS_SELECTOR,
                "[data-testid='virtuoso-item-list'] a.MuiListItemButton-root"
            ))
        )

        self.driver.execute_script("arguments[0].scrollIntoView(true);", first)
        first.click()
        time.sleep(1)

    def get_last_message(self):
        wait = WebDriverWait(self.driver, 10)
        msg = wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "div[role='article']:last-child"))
        )
        return msg.text.strip()

    def last_message_contains(self, text):
        wait = WebDriverWait(self.driver, 10)
        wait.until(
            EC.text_to_be_present_in_element(
                (By.CSS_SELECTOR, "div[role='article']:last-child"),
                text
            )
        )
        return True

    # ==========================
    #   메시지 수정 버튼
    # ==========================

    def open_edit_mode(self):
        wait = WebDriverWait(self.driver, 10)
        msg = wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "div[role='article']:last-child"))
        )

        # hover
        ActionChains(self.driver).move_to_element(msg).perform()

        # 버튼이 바로 안 뜨면 2번 시도
        edit_btn = None
        for _ in range(2):
            try:
                edit_btn = wait.until(
                    EC.element_to_be_clickable((By.CSS_SELECTOR, "button.edit-message"))
                )
                break
            except:
                time.sleep(1)

        if not edit_btn:
            raise AssertionError("edit-message 버튼을 찾지 못함")

        # display:none 제거
        self.driver.execute_script(
            "arguments[0].style.visibility='visible'; arguments[0].style.display='block';",
            edit_btn
        )
        self.driver.execute_script("arguments[0].scrollIntoView(true);", edit_btn)

        edit_btn.click()

    # ==========================
    #   Edit textarea
    # ==========================

    def input_edit_text(self, text):
        wait = WebDriverWait(self.driver, 10)
        box = wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "textarea#edit-chat-input"))
        )
        box.send_keys(text)

    def set_edit_text(self, text):
        wait = WebDriverWait(self.driver, 10)
        box = wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "textarea#edit-chat-input"))
        )

        # 전체 선택 → 삭제 → 입력
        box.send_keys(Keys.CONTROL, 'a')
        box.send_keys(Keys.DELETE)
        box.send_keys(text)

    # ==========================
    #   확인 / 취소 버튼
    # ==========================

    def cancel_edit(self):
        wait = WebDriverWait(self.driver, 10)

        cancel_btn = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "(//button[span[text()='취소']])[last()]")
            )
        )
        self.driver.execute_script("arguments[0].scrollIntoView(true);", cancel_btn)
        self.driver.execute_script("arguments[0].click();", cancel_btn)

        wait.until(
            EC.invisibility_of_element_located((By.CSS_SELECTOR, "textarea#edit-chat-input"))
        )

    def confirm_edit(self):
        wait = WebDriverWait(self.driver, 10)

        confirm_btn = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "button.confirm-edit"))
        )
        self.driver.execute_script("arguments[0].scrollIntoView(true);", confirm_btn)
        self.driver.execute_script("arguments[0].click();", confirm_btn)

        wait.until(
            EC.invisibility_of_element_located((By.CSS_SELECTOR, "textarea#edit-chat-input"))
        )

    # ==========================
    #   상태 체크
    # ==========================

    def is_edit_mode(self):
        try:
            elem = self.driver.find_element(By.CSS_SELECTOR, "textarea#edit-chat-input")
            return elem.is_displayed()
        except:
            return False
