import pytest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from src.pages.login_page import LoginPage

class TestagentFind:
    #TC_105
    def test_agent_find(self, driver):

        wait = WebDriverWait(driver, 10)

        findagentButton = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, 'a[href="/ai-helpy-chat/agent"]'))
        )
        findagentButton.click()

        assert findagentButton, "버튼을 찾지 못함"

        print("✅ 에이전트 탐색 버튼 클릭 성공!")