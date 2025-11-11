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
from selenium.webdriver.common.action_chains import ActionChains

class Testagentmyagent:
    # TC_120: 내 에이전트 기능테스트
    def test_agent_myagent(self, driver_browser): 

        wait = WebDriverWait(driver_browser, 15)
        
        print("➡️ 에이전트 탐색 버튼 클릭 시도")
        
        MAX_RETRIES = 3
        LOCATOR = (By.CSS_SELECTOR, 'a[href="/ai-helpy-chat/agent"]')
        
        for attempt in range(MAX_RETRIES):
            try:
                findagentButton = wait.until(
                    EC.element_to_be_clickable(LOCATOR)
                )
                findagentButton.click()
                print("✅ 에이전트 탐색 버튼 클릭 성공")
                break
                
            except StaleElementReferenceException:
                if attempt < MAX_RETRIES - 1:
                    print("⚠️ StaleElementReferenceException 발생")
                    time.sleep(1)
                    continue
                else:
                    raise
            except Exception as e:
                raise e 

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
        
        #TC-121 : 출력된 에이전트 별 제목, 공개범위, 편집 아이콘, 삭제 아이콘 확인     
        try:
             first_agent_card.find_element(By.CSS_SELECTOR, "p.MuiTypography-body1") 
             first_agent_card.find_element(By.CSS_SELECTOR, "span.MuiTypography-caption") 
             print("✅ 테스트 성공: 에이전트 제목 및 공개범위 텍스트 출력 확인")
        except NoSuchElementException:
             assert False, "❌ 테스트 실패: 에이전트 제목 또는 공개범위 텍스트 요소를 찾지 못함"
        
        AGENT_CARD_LOCATOR = (By.CSS_SELECTOR, "a.MuiCard-root")
        try:
            first_agent_card = wait.until(EC.visibility_of_element_located(AGENT_CARD_LOCATOR))
            print("✅ 첫 번째 에이전트 카드 갱신 성공.")
        except TimeoutException:
            assert False, "❌ 테스트 실패: 목록에 표시할 에이전트 카드가 없음"
        
        PEN_BUTTON_XPATH = "./div[3]/button[1]"
        TRASH_BUTTON_XPATH = "./div[3]/button[2]"

        try:
            pen_icon_element = first_agent_card.find_element(By.XPATH, PEN_BUTTON_XPATH)
            wait.until(EC.visibility_of(pen_icon_element))
            print("✅ 테스트 성공: 펜 아이콘이 정상적으로 출력됨")
        except (NoSuchElementException, TimeoutException):
            assert False, "❌ 테스트 실패: 펜 아이콘이 출력되지 않거나 카드 내에서 찾을 수 없음"
        try:
            trash_icon_element = first_agent_card.find_element(By.XPATH, TRASH_BUTTON_XPATH)
            wait.until(EC.visibility_of(trash_icon_element))
            print("✅ 테스트 성공: 휴지통 아이콘이 정상적으로 출력됨")
        except (NoSuchElementException, TimeoutException):
            assert False, "❌ 테스트 실패: 휴지통 아이콘이 출력되지 않거나 카드 내에서 찾을 수 없음"
            
        print("✅ 테스트 성공")

        #TC-122 : 편집 아이콘 버튼 클릭

        try:
            pen_icon_element = first_agent_card.find_element(By.XPATH, PEN_BUTTON_XPATH)
            wait.until(EC.element_to_be_clickable(pen_icon_element))
            pen_icon_element.click()
            print("✅ 테스트 성공: 펜 아이콘이 정상적으로 클릭됨")
        except (NoSuchElementException, TimeoutException):
            assert False, "❌ 테스트 실패: 펜 아이콘이 클릭 되지 않음"