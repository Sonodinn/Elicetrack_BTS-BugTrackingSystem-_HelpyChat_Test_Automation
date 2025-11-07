import time
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class TestChatMenu:

    def _open_first_menu(self, driver):
        # [...] 메뉴 열기
        wait = WebDriverWait(driver, 15)
        first_item = wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "[data-testid='virtuoso-item-list'] a"))
        )
        first_title = first_item.find_element(By.TAG_NAME, "p").text.strip()
        first_href = first_item.get_attribute("href").strip()

        # [...] 강제 노출
        driver.execute_script("""
            const btn = arguments[0].querySelector('.menu-button button');
            if (btn) {
                btn.style.opacity = '1';
                btn.style.visibility = 'visible';
                btn.style.pointerEvents = 'auto';
            }
        """, first_item)
        time.sleep(1)

        # [...] 클릭
        menu_button = first_item.find_element(By.CSS_SELECTOR, ".menu-button button")
        driver.execute_script("arguments[0].click();", menu_button)
        time.sleep(1)
        return first_title, first_href

    # TC-059: 채팅 히스토리 - 대화 목록 - 세션 삭제
    def test_delete_chat(self, driver):
        wait = WebDriverWait(driver, 15)
        title, href = self._open_first_menu(driver)

        # [Delete] 클릭
        delete_menu = wait.until(EC.element_to_be_clickable((By.XPATH, "//p[text()='Delete']")))
        delete_menu.click()

        confirm_delete = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[text()='Delete']")))
        confirm_delete.click()

        # 삭제 여부 확인
        def chat_deleted(drv):
            try:
                hrefs = [i.get_attribute("href").strip() for i in drv.find_elements(
                    By.CSS_SELECTOR, "[data-testid='virtuoso-item-list'] a")]
                return href not in hrefs
            except Exception:
                return False

        WebDriverWait(driver, 15).until(chat_deleted)
        hrefs_after = [
            i.get_attribute("href").strip()
            for i in driver.find_elements(By.CSS_SELECTOR, "[data-testid='virtuoso-item-list'] a")
        ]
        assert href not in hrefs_after, f"'{title}' 세션이 삭제되지 않음({href})"
        print(f"'{title}' 세션 삭제됨({href})")

    # TC-060: 채팅 히스토리 - 대화 목록 - 세션 이름 변경
    def test_rename_chat(self, driver):
        wait = WebDriverWait(driver, 15)
        title, href = self._open_first_menu(driver)

        # [Rename] 클릭
        rename_menu = wait.until(EC.element_to_be_clickable((By.XPATH, "//span[text()='Rename']")))
        rename_menu.click()

        # 입력창 대기
        input_box = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='text']")))

        # 이름 변경
        new_name = f"{title}_renamed"
        input_box.clear()
        input_box.send_keys(new_name)
        time.sleep(1)
        input_box.submit()

        # 변경 반영 확인
        def renamed(drv):
            try:
                titles = [i.text.strip() for i in drv.find_elements(
                    By.CSS_SELECTOR, "[data-testid='virtuoso-item-list'] a p") if i.text.strip()]
                return new_name in titles
            except Exception:
                return False

        WebDriverWait(driver, 15).until(renamed)
        titles_after = [
            i.text.strip()
            for i in driver.find_elements(By.CSS_SELECTOR, "[data-testid='virtuoso-item-list'] a p")
            if i.text.strip()
        ]
        assert new_name in titles_after, f"'{title}' → '{new_name}' 세션 이름이 변경되지 않음"
        print(f"'{title}' → '{new_name}' 세션 이름 변경됨")