import pytest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from src.pages.login_page import LoginPage
# 테스트페이지: https://qaproject.elice.io/ai-helpy-chat

class TestPlusImage:
    def test_chatplus_click_image_cancel(self, driver):
    
        plusButton = driver.find_element(By.XPATH, '//*[@id="message-composer"]/div[2]/div/button[1]')
        plusButton.click()

        newImageBtn = driver.find_element(By.XPATH, "/html/body/div[3]/div[3]/ul/div[2]")
        newImageBtn.click()

        newImageCancelBtn = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.XPATH, '//*[@id="message-composer"]/div[2]/div[2]/div/li/div[2]'))
        )
        # newImageCancelBtn = driver.find_element(By.XPATH, '//*[@id="message-composer"]/div[2]/div[2]/div/li/div[2]')
            # 3. ActionChains 객체 생성
        actions = ActionChains(driver)
            # 4. 대상 요소로 마우스 이동 (마우스 오버)
        actions.move_to_element(newImageCancelBtn).perform()
        time.sleep(2)
        # //*[@id=":rh:"]/div[1]/button[1]
        # 5. 마우스 오버 후 나타나는 숨겨진 요소 찾기 및 상호작용
        # 예시: sub_menu 라는 id를 가진 요소가 나타난다고 가정
        # 요소가 나타날 때까지 명시적으로 기다립니다
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.XPATH, '//*[@id="message-composer"]/div[2]/div[2]/div/li/div[1]/button[1]'))
        )
        
        sub_menu_element = driver.find_element(By.XPATH, '//*[@id="message-composer"]/div[2]/div[2]/div/li/div[1]/button[1]')
        print(type(sub_menu_element))
            # 6. 나타난 요소와 상호작용 (예: 클릭)
        sub_menu_element.click()

        time.sleep(2)

        chatInput = driver.find_element(By.CSS_SELECTOR, 'textarea[placeholder="메시지를 입력하세요..." ]')
        chatInput.send_keys("안녕 띵똥")
        chatSend = driver.find_element(By.ID, "chat-submit")
        chatSend.click()

        time.sleep(10)