from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys 
from selenium.webdriver.support.ui import Select
# import pytest
import time

driver = webdriver.Chrome() # 웹드라이버 실행

driver.get("https://qatrack.elice.io/ai-helpy-chat")

# 명시적 대기 추가!!!!
# wait = WebDriverWait(driver, 10)
time.sleep(2)
email = driver.find_element(By.ID, ":r0:")
email.send_keys("gpwlsdl153@naver.com")
time.sleep(2) 
pw = driver.find_element(By.NAME, "password")
pw.send_keys("1q2w3e4r!")
driver.find_element(By.ID, ":r3:").click()
time.sleep(5) 
plusButton = driver.find_element(By.XPATH, '//*[@id="message-composer"]/div[2]/div/button[1]')
plusButton.click()

time.sleep(5) 

newImageBtn = driver.find_element(By.XPATH, "/html/body/div[3]/div[3]/ul/div[2]")
newImageBtn.click()
chatInput = driver.find_element(By.CSS_SELECTOR, 'input[placeholder="메시지를 입력하세요..."]')
chatInput.send_keys("하코다테 여행 추천 코스 알려주고 5박 6일 일정 짜줘")
chatSend = driver.find_element(By.ID, "chat-submit")
chatSend.click()

# plus_menu = driver.find_elements(By.XPATH, "/html/body/div[3]/div[3]/ul")

# print(type(plus_menu))
# for i in range(len(plus_menu)):
    # print(f"인덱스:{i}")
# plusMenu = ""
# for plusMenu in plus_menu:
#     print(type(plusMenu))
#     print(plusMenu.text)

# target_text = "이미지 생성"

# for element in plus_menu:
#     if element.text == target_text:
#         element.click()
#         break

time.sleep(6)
# driver.refresh()
driver.quit() # 웹드라이버 종료