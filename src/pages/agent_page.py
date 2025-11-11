import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import StaleElementReferenceException

class AgentPage:

    EXPLORE_LOCATOR = (By.CSS_SELECTOR, 'a[href="/ai-helpy-chat/agent"]')
    MAX_RETRIES = 3
    WAIT_TIMEOUT = 15

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, self.WAIT_TIMEOUT)

    def click_explore_agent_button(self):       
        print("➡️ AgentPage 객체를 사용하여 에이전트 탐색 버튼 클릭 시도")
        
        for attempt in range(self.MAX_RETRIES):
            try:
                exploreButton = self.wait.until(EC.element_to_be_clickable(self.EXPLORE_LOCATOR))
                exploreButton.click()
                print("✅ 에이전트 탐색 버튼 클릭 성공")
                
                self.wait.until(EC.url_contains("/ai-helpy-chat/agent"))
                print("✅ 페이지 이동 완료 확인")
                return True 
                
            except StaleElementReferenceException:
                if attempt < self.MAX_RETRIES - 1:
                    print("⚠️ StaleElementReferenceException 발생")
                    time.sleep(1)
                    continue
                else:
                    # 최종 시도 실패 시 예외를 다시 발생시켜 테스트 실패 처리
                    raise
            except Exception as e:
                print(f"❌ 버튼 클릭 또는 페이지 이동 중 예상치 못한 오류 발생: {e}")
                raise