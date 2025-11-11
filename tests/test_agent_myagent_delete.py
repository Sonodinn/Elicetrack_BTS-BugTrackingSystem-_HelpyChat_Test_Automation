import pytest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import StaleElementReferenceException, TimeoutException, NoSuchElementException
from src.pages.login_page import LoginPage
from src.pages.main_page import MainPage
from src.pages.agent_page import AgentPage

class Testagentmyagentdelete:
    # TC_123: 내 에이전트 삭제테스트
    def test_agent_myagent_delete(self, driver_browser): 

        agent_page = AgentPage(driver_browser)
        wait = WebDriverWait(driver_browser, 15)

        try:
            agent_page.click_explore_agent_button()
        except Exception as e:
            pytest.fail("❌ 에이전트 버튼 탐색 실패")

        wait.until(EC.url_contains("/ai-helpy-chat/agent")) 

        MY_AGENT_LOCATOR = (By.XPATH, "//a[text()='내 에이전트']")
        try:
            my_agent_button = wait.until(EC.element_to_be_clickable(MY_AGENT_LOCATOR))
            my_agent_button.click()
            print("✅ '내 에이전트' 페이지 이동 완료")
        except TimeoutException:
            assert False, "❌ 테스트 실패: '내 에이전트' 버튼을 찾을 수 없음"

        LIST_CONTAINER_LOCATOR = (By.CSS_SELECTOR, "div.MuiContainer-root.MuiContainer-maxWidthLg.css-irgchr")
        try:
            list_container = wait.until(EC.visibility_of_all_elements_located(LIST_CONTAINER_LOCATOR))
            print("✅ 테스트 성공: '목록 컨테이너가 정상적으로 출력")
        except TimeoutException:
            assert False, "❌ 테스트 실패: 목록 컨테이너가 출력 되지 않음"

        AGENT_CARD_LOCATOR = (By.CSS_SELECTOR, "a.MuiCard-root")

        try:
            first_agent_card = wait.until(EC.visibility_of_element_located(AGENT_CARD_LOCATOR))
            print("✅ 첫 번째 에이전트 카드 찾기 성공.")
        except TimeoutException:
             assert False, "❌ 테스트 실패: 목록에 표시할 에이전트 카드가 없음"

        try:
            first_agent_card = wait.until(EC.visibility_of_element_located(AGENT_CARD_LOCATOR))
            print("✅ 첫 번째 에이전트 카드 찾기 성공.")
        except TimeoutException:
             assert False, "❌ 테스트 실패: 목록에 표시할 에이전트 카드가 없음"

        TRASH_BUTTON_XPATH = "./div[3]/button[2]"

        try:
            trash_icon_element = first_agent_card.find_element(By.XPATH, TRASH_BUTTON_XPATH)
            wait.until(EC.element_to_be_clickable(trash_icon_element))
            trash_icon_element.click()
            print("✅ 테스트 성공: 휴지통 아이콘이 정상적으로 클릭됨")
        except (NoSuchElementException, TimeoutException):
            assert False, "❌ 테스트 실패: 휴지통 아이콘이 클릭 되지 않음"
        
        FINAL_DELETE_BUTTON_LOCATOR = (By. XPATH, "//button[text()='삭제']")
        try:
            delete_button = wait.until(EC.visibility_of_element_located(FINAL_DELETE_BUTTON_LOCATOR))
            wait.until(EC.element_to_be_clickable(delete_button))
            delete_button.click()
            print("✅ 테스트 성공: 최종 '삭제' 버튼 클릭 성공")
        except TimeoutException:
            assert False, "❌ 테스트 실패: 삭제 확인 모달의 최종 '삭제' 버튼을 찾지 못함"