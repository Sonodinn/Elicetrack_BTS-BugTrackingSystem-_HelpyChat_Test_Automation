# test/conftest.py
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_experimental_option("detach", True)
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(options=options)
    driver.get("https://qaproject.elice.io/ai-helpy-chat")
    time.sleep(2)

    # ✅ 이메일 입력
    email_input = driver.find_element(By.CSS_SELECTOR, "input[type='email']")
    email_input.send_keys("julietcliff1@naver.com")

    # ✅ 비밀번호 입력
    pw_input = driver.find_element(By.CSS_SELECTOR, "input[type='password']")
    pw_input.send_keys("dlwndud123!")

    # ✅ 로그인 버튼
    login_btn = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
    login_btn.click()

    time.sleep(5)  # 로그인 완료 대기

    yield driver
