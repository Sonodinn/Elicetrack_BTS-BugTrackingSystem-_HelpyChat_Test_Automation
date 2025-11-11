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
        plus_btn_enabled = True

        for idx, menu_text in enumerate(menu_names):
            if not plus_btn_enabled:
                print("❌ + 버튼 비활성화 상태, 더 이상 메뉴 선택 불가")
                break

            # 메뉴 클릭
            menu_item = wait.until(
                EC.element_to_be_clickable(
                    (By.XPATH, f'//span[contains(text(),"{menu_text}")]')
                )
            )
            menu_item.click()

            # 마우스 오버 + X 버튼 클릭
            chat_page.chatplus_x_btn_click()

            # 마지막 메뉴이면 + 버튼 비활성화
            if idx == len(menu_names) - 1:
                plus_btn_enabled = False
            else:
                # 다음 메뉴 선택을 위해 다시 + 버튼 클릭
                chat_page.chatplus_plus_btn_click()



        # # 각 메뉴 클릭 후 취소 버튼 누르기 반복
        # for menu_text in menu_names:
        #     menu_item = wait.until(
        #         EC.element_to_be_clickable(
        #             (By.XPATH, f'//span[contains(text(),"{menu_text}")]')
        #         )
        #     )
        #     menu_item.click()
        #     time.sleep(1)

        #     # 마우스 오버 + X 버튼 클릭
        #     chat_page.chatplus_x_btn_click()
        #     time.sleep(1)

        #     # 다시 + 버튼 열기 (다음 메뉴 선택용)
        #     chat_page.chatplus_plus_btn_click()