import pytest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from src.pages.login_page import LoginPage
from src.pages.main_page import MainPage
from src.pages.chat_page import ChatPage
from src.utils import locator
# 테스트페이지: https://qaproject.elice.io/ai-helpy-chat

class TestPlusMenuCancel:
    def test_chatplus_menu_cancel(self, driver_browser):
        wait = WebDriverWait(driver_browser, 10)
        chat_page = ChatPage(driver_browser)

        chat_page.chatplus_plus_btn_click()

        menu_names = ["이미지 생성", "심층 조사", "구글 검색", "퀴즈 생성", "PPT 생성"]

        for idx, menu_text in enumerate(menu_names):
            # 메뉴 클릭
            menu_item = wait.until(
                EC.element_to_be_clickable((By.XPATH, f'//span[contains(text(),"{menu_text}")]'))
            )
            time.sleep(0.3)
            menu_item.click()
            selected_menu = wait.until(
                EC.presence_of_element_located((By.CLASS_NAME, "css-1b181kx"))
            )
            assert selected_menu.is_displayed(), f"❌ 메뉴 '{menu_text}' 선택 후 표시되지 않음"

            # 마우스 오버 + X 버튼 클릭
            chat_page.chatplus_x_btn_click()

            canceled = driver_browser.find_elements(By.CLASS_NAME, "css-1b181kx")
            assert len(canceled) == 0, f"❌ 메뉴 '{menu_text}' 취소 실패 (아직 화면에 남아 있음)"

            # 마지막 메뉴 아니면 버튼 클릭
            if idx < len(menu_names) - 1:
                chat_page.chatplus_plus_btn_click()
