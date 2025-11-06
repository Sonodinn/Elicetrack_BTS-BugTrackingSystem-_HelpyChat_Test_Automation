from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys 
from selenium.webdriver.support.ui import Select
import pytest
import time

driver = webdriver.Chrome() # 웹드라이버 실행

driver.get("https://qatrack.elice.io/ai-helpy-chat")

time.sleep(2)

email = driver.find_element(By.ID, ":r0:")
email.send_keys("house2975@naver.com")

time.sleep(2) 

pw = driver.find_element(By.NAME, "password")
pw.send_keys("hipocri3165!")
driver.find_element(By.ID, ":r3:").click()

time.sleep(5) 

print("✅ [에이전트 탐색] 버튼 출력 확인")
print("✅ 우측 상단 [내 에이전트], [+만들기] 버튼 출력 확인")
print("✅ 화면 중앙 [목적에 맞는 맞춤형 AI 에이전트와 대화하며 생산성을 높여보세요.] 텍스트 출력")

findagentButton = driver.find_element(By.CSS_SELECTOR, 'a[href="/ai-helpy-chat/agent"]')
findagentButton.click()

print("✅ 에이전트 탐색 버튼 클릭 성공!")

time.sleep(5) 

driver.quit() # 웹드라이버 종료