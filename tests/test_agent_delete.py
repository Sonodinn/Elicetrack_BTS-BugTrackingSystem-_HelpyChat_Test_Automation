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

class Testagentdelete:
    # TC_118: 에이전트 삭제 기능 테스트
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
                print(f"✅ 에이전트 탐색 버튼 클릭 성공")
                break
                
            except StaleElementReferenceException:
                if attempt < MAX_RETRIES - 1:
                    print(f"⚠️ StaleElementReferenceException 발생")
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

        EDIT_BUTTON_LOCATOR = (By.XPATH, "//li[contains(., '삭제')]")
        edit_button = wait.until(EC.element_to_be_clickable(EDIT_BUTTON_LOCATOR))
        wait.until(EC.element_to_be_clickable(edit_button))
        edit_button.click()

    #TC-118 : 에이전트 삭제 취소 버튼 작동 테스트

        CANCEL_BUTTON_LOCATOR = (By. XPATH, "//button[text()='취소']")
        print("➡️ 삭제 확인 모달의 '취소' 버튼 클릭 시도")
        try:
            # 취소 버튼이 화면에 나타날 때까지 대기 (모달이 떴는지 확인)
            cancel_button = wait.until(EC.visibility_of_element_located(CANCEL_BUTTON_LOCATOR))
            wait.until(EC.element_to_be_clickable(cancel_button))
            cancel_button.click()
            print("✅ '취소' 버튼 클릭 성공")
        except TimeoutException:
            assert False, "❌ 테스트 실패: 삭제 확인 모달의 '취소' 버튼을 찾지 못함"
            
        # 6. 모달이 사라졌는지 확인 (취소 성공 확인)
        wait.until(EC.invisibility_of_element_located(CANCEL_BUTTON_LOCATOR))
        print("✅ 테스트 성공: 삭제 모달이 사라져 취소가 성공적으로 완료")
        
        time.sleep(1) # 시각적 확인을 위한 잠시 대기

    #TC-119 : 에이전트 삭제 완료 테스트

        hamburger_button.click()
        print("➡️ 메뉴에서 '삭제' 버튼 재클릭 시도")
        try:
            delete_menu_button_reopen = wait.until(EC.element_to_be_clickable(EDIT_BUTTON_LOCATOR))
            delete_menu_button_reopen.click()
            print("✅ 테스트 성공 : '삭제' 메뉴 재클릭")
        except TimeoutException:
             assert False, "❌ 테스트 실패: 재진입 시 드롭다운 메뉴에서 '삭제' 버튼을 찾지 못함."

        
        print("➡️ 삭제 모달의 최종 '삭제' 버튼 클릭 시도")

        FINAL_DELETE_BUTTON_LOCATOR = (By. XPATH, "//button[text()='삭제']")
        try:
            delete_button = wait.until(EC.visibility_of_element_located(FINAL_DELETE_BUTTON_LOCATOR))
            wait.until(EC.element_to_be_clickable(delete_button))
            delete_button.click()
            print("✅ 테스트 성공: 최종 '삭제' 버튼 클릭 성공")
        except TimeoutException:
            assert False, "❌ 테스트 실패: 삭제 확인 모달의 최종 '삭제' 버튼을 찾지 못함"