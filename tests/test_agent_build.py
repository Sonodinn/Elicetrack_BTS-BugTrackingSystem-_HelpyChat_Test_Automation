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

time.sleep(1)

email = driver.find_element(By.ID, ":r0:")
email.send_keys("house2975@naver.com")

time.sleep(1) 

pw = driver.find_element(By.NAME, "password")
pw.send_keys("hipocri3165!")
driver.find_element(By.ID, ":r3:").click()

time.sleep(5) 

findagentButton = driver.find_element(By.CSS_SELECTOR, 'a[href="/ai-helpy-chat/agent"]')
findagentButton.click()

time.sleep(5)

buildButton = driver.find_element(By.CSS_SELECTOR, 'a[href="/ai-helpy-chat/agent/builder"]')
buildButton.click()

time.sleep(5)

print("✅ 만들기 버튼 클릭 완료")

time.sleep(5)

username_field = driver.find_element(By.NAME, "name")
username_field.send_keys("가사로 노래찾기")

print("✅ 이름 입력 완료")

time.sleep(10)
#-------------------error------------------------
description_field = driver.find_element(By.NAME, "description")
description_field.send_keys("가사를 입력하면 해당 노래를 찾아주는 에이전트입니다.")

print("✅ 설명 입력 완료")

time.sleep(10)

systemPrompt_field = driver.find_elemeent(By.NAME, "systemPrompt")
systemPrompt_field.send_keys("가사를 입력하면 제목-가수이름을 출력, 정확하지 않은 가사여도 90% 비슷한 노래 가사를 찾아서 출력함")

print("✅ 규칙 입력 완료")

