import time
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys

# ---------------------------
#  TC-065 : 채팅 히스토리 – 실시간 반영
# ---------------------------
@pytest.mark.usefixtures("driver_browser_1", "driver_browser_2")
class TestHistorySync:
    """브라우저 간 실시간 반영 테스트"""

    def _open_first_session(self, driver):
        wait = WebDriverWait(driver, 15)
        session = wait.until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, "[data-testid='virtuoso-item-list'] a.MuiListItemButton-root")
            )
        )
        driver.execute_script("arguments[0].click();", session)
        wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "div[role='article']")))

    def _send_message(self, driver, text):
        wait = WebDriverWait(driver, 10)
        input_box = wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "textarea[placeholder*='메시지']"))
        )
        input_box.send_keys(text)
        input_box.send_keys(Keys.ENTER)
        return text

    # TC-065 : 채팅 히스토리 – 히스토리 보기 – 실시간 반영
    def test_realtime_sync_between_browsers(self, driver_browser_1, driver_browser_2):
        """브라우저 1에서 전송한 메시지가 브라우저 2에 실시간 반영되는지 확인"""
        self._open_first_session(driver_browser_1)
        self._open_first_session(driver_browser_2)

        sent_text = self._send_message(driver_browser_1, "실시간 동기화 테스트")
        wait2 = WebDriverWait(driver_browser_2, 15)

        # 브라우저2에서 메시지가 새로 생길 때까지 대기
        def new_message_appeared(driver):
            messages = driver.find_elements(By.CSS_SELECTOR, "div[role='article']")
            return any(sent_text in m.text for m in messages)

        wait2.until(new_message_appeared)
        print("[PASS] 브라우저2에 실시간 반영됨")

        assert any(sent_text in m.text for m in driver_browser_2.find_elements(By.CSS_SELECTOR, "div[role='article']")), \
            "다른 브라우저에 메시지가 실시간 반영되지 않음"

# ---------------------------
#  TC-066 : 채팅 히스토리 – 이전 세션 수정
# ---------------------------
@pytest.mark.usefixtures("driver_browser")
class TestEditOldMessage:
    """이전 대화 수정 후 이후 응답 갱신 테스트"""

    def _open_first_session(self, driver):
        wait = WebDriverWait(driver, 15)
        session = wait.until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, "[data-testid='virtuoso-item-list'] a.MuiListItemButton-root")
            )
        )
        driver.execute_script("arguments[0].click();", session)
        wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "div[role='article']")))

    def _get_messages(self, driver):
        return [m.text.strip() for m in driver.find_elements(By.CSS_SELECTOR, "div[role='article']") if m.text.strip()]

    # TC-066 : 채팅 히스토리 – 이전 세션 수정
    def test_edit_previous_message_refreshes_response(self, driver_browser):
        """이전 메시지를 수정하면 그 이후 대화가 새로 생성되는지 확인"""
        self._open_first_session(driver_browser)
        wait = WebDriverWait(driver_browser, 10)

        msgs_before = self._get_messages(driver_browser)
        assert len(msgs_before) >= 3, "테스트를 위해 최소 3개의 대화가 필요함"

        # 두 번째 메시지 hover → 수정 버튼 클릭
        second_msg = driver_browser.find_elements(By.CSS_SELECTOR, "div[role='article']")[1]
        driver_browser.execute_script("arguments[0].scrollIntoView({block:'center'});", second_msg)
        driver_browser.execute_script(
            "arguments[0].parentElement.querySelector('button.edit-message').click();", second_msg
        )

        # 수정 수행
        input_box = wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "textarea#edit-chat-input"))
        )
        input_box.clear()
        input_box.send_keys("[수정된 이전 메시지]")
        confirm_btn = driver_browser.find_element(By.CSS_SELECTOR, "button.confirm-edit")
        driver_browser.execute_script("arguments[0].click();", confirm_btn)

        # 새 응답(수정된 이후 메시지)이 갱신될 때까지 대기
        def response_updated(driver):
            current = self._get_messages(driver)
            return len(current) >= len(msgs_before) and current[-1] != msgs_before[-1]

        WebDriverWait(driver_browser, 20).until(response_updated)

        msgs_after = self._get_messages(driver_browser)
        print(f"[PASS] 수정 이후 메시지 변경 감지: '{msgs_before[-1]}' → '{msgs_after[-1]}'")

        assert msgs_after[-1] != msgs_before[-1], "이전 메시지 수정 후 후속 답변이 갱신되지 않음"
