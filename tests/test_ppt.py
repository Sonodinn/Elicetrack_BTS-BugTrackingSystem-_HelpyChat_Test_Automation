import os
import pytest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from pathlib import Path
from src.pages.login_page import LoginPage
from src.pages.main_page import MainPage
from src.pages.chat_plus_page import ChatPage
from src.pages.base_page import BasePage
from src.utils import locator
# 테스트페이지: https://qaproject.elice.io/ai-helpy-chat

class TestPlusPPT:
    def ppt(self, chat_page, driver_browser):
        wait = WebDriverWait(driver_browser, 15)
        chat_page.chatplus_plus_menu_click("presentation-screenIcon")
        chat_page.chatplus_send_message("순창 고추장 소개 PPT 만들어줘")
        chat_page.wait_for_answer(min_length=20, timeout=60)

        ppt_action_btn = wait.until(
            EC.presence_of_all_elements_located((By.XPATH, "//button[text()='취소' or text()='시작']"))
        )
        assert ppt_action_btn, "❌ ppt 답변 수신 실패 (취소/시작 버튼 없음)"
        return ppt_action_btn

    def test_chatplus_ppt_send(self, chat_page, driver_browser):
        self.ppt(chat_page, driver_browser)

    def test_chatplus_ppt_cancel(self, driver_browser):
        wait = WebDriverWait(driver_browser, 40)
        ppt_cancel = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[text()='취소']"))
        )
        driver_browser.execute_script("arguments[0].scrollIntoView({block: 'center'});", ppt_cancel)
        ppt_cancel.click()
        
        wait.until(EC.invisibility_of_element_located((By.XPATH, "//button[text()='취소']")))
        assert not driver_browser.find_elements(By.XPATH, "//button[text()='취소']"), "❌ 취소 버튼 클릭 실패"
    
    def test_chatplus_ppt_start(self, chat_page, driver_browser):
        wait = WebDriverWait(driver_browser, 40)
        self.ppt(chat_page, driver_browser)

        ppt_start_btn = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'생성')]"))
        )
        driver_browser.execute_script("arguments[0].scrollIntoView({block: 'center'});", ppt_start_btn)
        ppt_start_btn.click()

        wait.until(EC.invisibility_of_element_located((By.XPATH, "//button[contains(text(),'생성')]")))
        assert not driver_browser.find_elements(By.XPATH, "//button[contains(text(),'생성')]"), "❌ 생성 버튼 클릭 실패"
