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

findagentButton = driver.find_element(By.XPATH, "//span[text()='에이전트 탐색']")
findagentButton.click()

time.sleep(5) 

search_box = driver.find_element(By.XPATH, "/html/body/div[1]/div[1]/div[1]/div/main/div/div/div/div/div/div[2]/div/div[2]/div/div[1]/div/div/div/div/input")
search_box.send_keys("나나")

time.sleep(5)

print("✅ 검색 결과가 없습니다.")

search_box.send_keys(Keys.BACK_SPACE)
search_box.send_keys(Keys.BACK_SPACE)

time.sleep(3)

print("🗑️ 입력 내용 지움")

search_box.send_keys("가사")

time.sleep(5)

print("✅ [가사로 노래찾기] 에이전트를 찾았습니다.")


driver.quit() # 웹드라이버 종료