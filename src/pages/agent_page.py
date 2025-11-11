import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import StaleElementReferenceException

class AgentPage:
    """
    에이전트 페이지와 관련된 웹 요소를 처리하는 페이지 객체(Page Object) 클래스
    """
    
    # --- 상수 정의 (Locator와 설정값) ---
    EXPLORE_LOCATOR = (By.CSS_SELECTOR, 'a[href="/ai-helpy-chat/agent"]')
    MAX_RETRIES = 3
    WAIT_TIMEOUT = 15

    def __init__(self, driver):
        """
        AgentPage 인스턴스를 초기화합니다.
        :param driver: Selenium WebDriver 인스턴스
        """
        self.driver = driver
        self.wait = WebDriverWait(self.driver, self.WAIT_TIMEOUT)

    def click_explore_agent_button(self):
        """
        에이전트 탐색 버튼을 클릭하고 StaleElementReferenceException을 처리합니다.
        페이지 이동이 완료될 때까지 기다립니다.
        """
        
        print("➡️ AgentPage 객체를 사용하여 에이전트 탐색 버튼 클릭 시도")
        
        for attempt in range(self.MAX_RETRIES):
            try:
                # 요소가 클릭 가능할 때까지 기다림
                exploreButton = self.wait.until(EC.element_to_be_clickable(self.EXPLORE_LOCATOR))
                exploreButton.click()
                print("✅ 에이전트 탐색 버튼 클릭 성공")
                
                # 버튼 클릭 후 URL이 변경될 때까지 기다려서 페이지 이동 완료를 확인
                self.wait.until(EC.url_contains("/ai-helpy-chat/agent"))
                print("✅ 페이지 이동 완료 확인")
                return True # 성공적으로 클릭 및 이동 완료
                
            except StaleElementReferenceException:
                if attempt < self.MAX_RETRIES - 1:
                    print(f"⚠️ StaleElementReferenceException 발생. 재시도 ({attempt + 1}/{self.MAX_RETRIES})")
                    time.sleep(1)
                    continue
                else:
                    # 최종 시도 실패 시 예외를 다시 발생시켜 테스트 실패 처리
                    raise
            except Exception as e:
                print(f"❌ 버튼 클릭 또는 페이지 이동 중 예상치 못한 오류 발생: {e}")
                raise