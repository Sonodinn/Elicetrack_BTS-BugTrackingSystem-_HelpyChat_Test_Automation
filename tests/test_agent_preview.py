import pytest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import StaleElementReferenceException, TimeoutException
from src.pages.login_page import LoginPage 
from src.pages.main_page import MainPage
from src.pages.agent_page import AgentPage

class TestagentPreview:
    # TC_112: 에이전트 미리보기 기능 테스트
    def test_agent_preview(self, driver_browser): 

        agent_page = AgentPage(driver_browser)
        wait = WebDriverWait(driver_browser, 15)

        try:
            agent_page.click_explore_agent_button()
        except Exception as e:
            pytest.fail("❌ 에이전트 버튼 탐색 실패")

        wait.until(EC.url_contains("/ai-helpy-chat/agent")) 

        BUILD_LOCATOR = (By.CSS_SELECTOR, 'a[href="/ai-helpy-chat/agent/builder"]')
        try:
            buildButton = wait.until(EC.element_to_be_clickable(BUILD_LOCATOR))
            buildButton.click()
            print("✅ 만들기 버튼 클릭 완료")
        except TimeoutException as e:
            assert False, "❌ 테스트 실패: 만들기 버튼을 찾지 못함"

        NAME_LOCATOR = (By.NAME, "name")
        username_field = wait.until(EC.presence_of_element_located(NAME_LOCATOR))
        username_field.send_keys("여행가이드 봇")
        
        PREVIEW_TEXT_LOCATOR = (By.CSS_SELECTOR, 'h6.MuiTypography-h6')
        EXPECTED_TEXT = "여행가이드 봇"
        try:
            wait.until(
                EC.text_to_be_present_in_element(PREVIEW_TEXT_LOCATOR, EXPECTED_TEXT),
                message="❌ 테스트 실패: 미리보기에 반영되지 않음"
            )
            
            preview_element = driver_browser.find_element(*PREVIEW_TEXT_LOCATOR)

            assert preview_element.text == EXPECTED_TEXT, \
                "❌ 테스트 실패: 미리보기에 반영되지 않음"
            
            print("✅ 테스트 성공: 미리보기에 반영됨")
            
        except TimeoutException as e:
            assert False, "❌ 테스트 실패: 미리보기에 반영되지 않음"

        time.sleep(5)       