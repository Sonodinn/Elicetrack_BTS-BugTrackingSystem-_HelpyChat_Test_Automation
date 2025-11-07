from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys 
from selenium.webdriver.support.ui import Select
import pytest
import time

driver = webdriver.Chrome() # 웹드라이버 실행

driver.get("https://qaproject.elice.io/ai-helpy-chat")

# 명시적 대기 추가!!!!
# wait = WebDriverWait(driver, 10)
time.sleep(2)
email = driver.find_element(By.ID, ":r0:")
email.send_keys("gpwlsdl153@naver.com")
pw = driver.find_element(By.NAME, "password")
pw.send_keys("1q2w3e4r!")
driver.find_element(By.ID, ":r3:").click()
time.sleep(4) 

# def test_plus_button_click():
# plusButton = driver.find_element(By.XPATH, '//*[@id="message-composer"]/div[2]/div/button[1]')
# plusButton.click()
# time.sleep(3) 

# 이미지 생성
deepdiveBtn = driver.find_element(By.XPATH, "/html/body/div[3]/div[3]/ul/div[3]")
deepdiveBtn.click()
time.sleep(1)

chatInput = driver.find_element(By.XPATH, '//*[@id="message-composer"]/div[2]/div[1]/textarea[1]')
chatInput.send_keys("후쿠오카와 사가 여행 5박 6일 일정 짜줘 한글로")
time.sleep(3)

chatSend = driver.find_element(By.ID, "chat-submit")
chatSend.click()
time.sleep(10) # 답변 제공될떄까지 유지되도록


time.sleep(6)
# driver.refresh()
driver.quit() # 웹드라이버 종료