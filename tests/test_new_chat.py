from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pytest
import time

# TC-054: 세션 생성
class TestNewChat:

  def open_search(self, driver):
      WebDriverWait(driver, 15).until(
          EC.element_to_be_clickable((By.XPATH, "//span[text()='검색']/ancestor::li"))
      ).click()
      return WebDriverWait(driver, 10).until(
          EC.presence_of_element_located((By.CSS_SELECTOR, "input[placeholder='대화 검색...']"))
      )
  
  def open_new_chat(self, driver):
        new_chat_btn = WebDriverWait(driver, 15).until(
            EC.element_to_be_clickable((By.XPATH, "//span[text()='새 대화']/ancestor::li"))
        )
        new_chat_btn.click()
        time.sleep(2)