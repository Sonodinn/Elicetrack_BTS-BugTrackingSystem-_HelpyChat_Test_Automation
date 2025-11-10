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
from selenium.webdriver.common.action_chains import ActionChains

class TestagentModify:
    # TC_116: 에이전트 수정 기능 테스트
    def test_agent_modify(self, driver_browser): 

        wait = WebDriverWait(driver_browser, 15)
        
        print("➡️ 에이전트 탐색 버튼 클릭 시도...")
        
        MAX_RETRIES = 3
        LOCATOR = (By.CSS_SELECTOR, 'a[href="/ai-helpy-chat/agent"]')
        
        for attempt in range(MAX_RETRIES):
            try:
                findagentButton = wait.until(
                    EC.element_to_be_clickable(LOCATOR)
                )
                findagentButton.click()
                print(f"✅ 에이전트 탐색 버튼 클릭 성공 (시도: {attempt + 1})")
                break
                
            except StaleElementReferenceException:
                if attempt < MAX_RETRIES - 1:
                    print(f"⚠️ StaleElementReferenceException 발생. 재시도... ({attempt + 1}/{MAX_RETRIES})")
                    time.sleep(1)
                    continue
                else:
                    raise
            except Exception as e:
                raise e 

        wait.until(EC.url_contains("/ai-helpy-chat/agent"))

        AGENT_CARD_LOCATOR = (By.XPATH, "//a[.//p[text()='가사로 노래찾기']]")

        agent_card_element = wait.until(
            EC.visibility_of_element_located(AGENT_CARD_LOCATOR)
        )
        
        actions = ActionChains(driver_browser)
        actions.move_to_element(agent_card_element).perform()

        HAMBURGER_LOCATOR_RELATIVE = (By.XPATH, ".//button[@aria-label='menu']")

        hamburger_button = agent_card_element.find_element(*HAMBURGER_LOCATOR_RELATIVE)
        wait.until(EC.element_to_be_clickable(hamburger_button))
        hamburger_button.click()

        EDIT_BUTTON_LOCATOR = (By.XPATH, "//li[contains(., '편집')]")
        edit_button = wait.until(EC.element_to_be_clickable(EDIT_BUTTON_LOCATOR))
        wait.until(EC.element_to_be_clickable(edit_button))
        edit_button.click()

    #TC-117 : 에이전트 수정 후 업데이트 확인

        NAME_LOCATOR = (By.NAME, "name")
        username_field = wait.until(EC.presence_of_element_located(NAME_LOCATOR))
        username_field.send_keys(Keys.CONTROL+"a")
        username_field.send_keys(Keys.DELETE)
        username_field.send_keys("노래찾기")

        UPDATE_BTN_LOCATOR = (By.CSS_SELECTOR, "button.MuiButton-containedPrimary")
        
        try:
            make_btn = wait.until(EC.element_to_be_clickable(UPDATE_BTN_LOCATOR))
            make_btn.click()
            print("✅ '만들기' 버튼 클릭 완료")
        except TimeoutException:
            assert False, "❌ 테스트 실패"

        
        print("➡️ 최종 '저장/게시' 버튼 클릭 시도...")
        
        SAVE_BTN_LOCATOR = (By.CSS_SELECTOR, 'button[form="publish-setting-form"]')
        
        try:
            save_btn = wait.until(EC.element_to_be_clickable(SAVE_BTN_LOCATOR))
            save_btn.click()
            print("✅ 최종 '저장/게시' 버튼 클릭 완료")
        except TimeoutException:
            assert False, "❌ 테스트 실패"