import time
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys


class TestMessageEdit:

    def _open_first_session(self, driver_browser):
        wait = WebDriverWait(driver_browser, 10)
        try:
            sidebar = driver_browser.find_element(By.CSS_SELECTOR, ".EliceLayoutSidenav-content")
            sidebar_visible = sidebar.is_displayed()
        except:
            sidebar_visible = False

        if not sidebar_visible:
            try:
                menu_btn = wait.until(
                    EC.element_to_be_clickable((By.CSS_SELECTOR, "button.MuiIconButton-root"))
                )
                menu_btn.click()
            except Exception:
                pass

        session_list = wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "[data-testid='virtuoso-item-list']"))
        )
        first_session = wait.until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, "[data-testid='virtuoso-item-list'] a.MuiListItemButton-root")
            )
        )
        driver_browser.execute_script("arguments[0].scrollIntoView(true);", first_session)
        first_session.click()
        time.sleep(1)

    def _get_last_message_text(self, driver_browser):
        wait = WebDriverWait(driver_browser, 10)
        msg = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "div[role='article']:last-child")))
        return msg.text.strip()

    def _click_edit_button(self, driver_browser):
        wait = WebDriverWait(driver_browser, 10)
        msg = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "div[role='article']:last-child")))
        ActionChains(driver_browser).move_to_element(msg).perform()

        edit_btn = None
        for _ in range(2):
            try:
                edit_btn = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button.edit-message")))
                break
            except:
                time.sleep(1)

        if not edit_btn:
            raise AssertionError("❌ 테스트 실패: 수정 버튼(edit-message)을 찾지 못함")

        driver_browser.execute_script(
            "arguments[0].style.visibility='visible'; arguments[0].style.display='block';", edit_btn
        )
        driver_browser.execute_script("arguments[0].scrollIntoView(true);", edit_btn)
        edit_btn.click()

    def _cancel_edit(self, driver_browser):
        wait = WebDriverWait(driver_browser, 5)
        cancel_btn = wait.until(
            EC.element_to_be_clickable((By.XPATH, "(//button[span[text()='취소']])[last()]"))
        )
        driver_browser.execute_script("arguments[0].scrollIntoView({block:'center'});", cancel_btn)
        driver_browser.execute_script("arguments[0].click();", cancel_btn)
        wait.until(EC.invisibility_of_element_located((By.CSS_SELECTOR, "textarea#edit-chat-input")))

    def _confirm_edit(self, driver_browser):
        wait = WebDriverWait(driver_browser, 5)
        confirm_btn = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "button.confirm-edit"))
        )
        driver_browser.execute_script("arguments[0].scrollIntoView({block:'center'});", confirm_btn)
        driver_browser.execute_script("arguments[0].click();", confirm_btn)
        wait.until(EC.invisibility_of_element_located((By.CSS_SELECTOR, "textarea#edit-chat-input")))
      
    # TC-069 : 채팅 - 전송 메시지 - 메시지 수정 기능 (버튼 클릭)
    def test_edit_mode_display(self, driver_browser):
        self._open_first_session(driver_browser)
        self._click_edit_button(driver_browser)

        wait = WebDriverWait(driver_browser, 10)
        edit_area = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "textarea#edit-chat-input")))
        assert edit_area.is_displayed(), "❌ 테스트 실패: 편집 영역이 표시되지 않음"
        assert "취소" in driver_browser.page_source
        assert "확인" in driver_browser.page_source

        driver_browser.refresh()
        time.sleep(1)

    # TC-070 : 채팅 - 전송 메시지 - 메시지 수정 기능 (취소)
    def test_edit_cancel(self, driver_browser):
        self._open_first_session(driver_browser)
        old_text = self._get_last_message_text(driver_browser)

        self._click_edit_button(driver_browser)
        wait = WebDriverWait(driver_browser, 10)
        input_box = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "textarea#edit-chat-input")))
        input_box.send_keys(" (수정 중)")
        self._cancel_edit(driver_browser)

        time.sleep(2)
        final_text = self._get_last_message_text(driver_browser)
        assert final_text == old_text, f"❌ 테스트 실패: 취소 후 메시지 {final_text}로 변경됨"

        driver_browser.refresh()
        time.sleep(1)

    # TC-071 : 채팅 - 전송 메시지 - 메시지 수정 기능 (완료)
    def test_edit_confirm(self, driver_browser):
        self._open_first_session(driver_browser)
        old_text = self._get_last_message_text(driver_browser)
        new_text = f"{old_text}_edited"

        self._click_edit_button(driver_browser)
        wait = WebDriverWait(driver_browser, 10)
        input_box = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "textarea#edit-chat-input")))
        input_box.send_keys(Keys.CONTROL, 'a')
        input_box.send_keys(Keys.DELETE)
        input_box.send_keys(new_text)
        self._confirm_edit(driver_browser)

        WebDriverWait(driver_browser, 15).until(
            EC.text_to_be_present_in_element((By.CSS_SELECTOR, "div[role='article']:last-child"), new_text)
        )
        assert new_text in driver_browser.page_source, "❌ 테스트 실패: 변경된 메시지가 표시되지 않음"

        driver_browser.refresh()
        time.sleep(1)
