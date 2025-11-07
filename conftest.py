import time
import pytest
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from src.pages.login_page import LoginPage


@pytest.fixture(scope="function")
def browser():  # fixture
    
    driver = webdriver.Chrome()  # 테스트마다 새 브라우저 실행
    driver.implicitly_wait(5)

    login_page = LoginPage(driver)  # 로그인 과정 통합
    login_page.login()

    WebDriverWait(driver, 15).until(
      EC.presence_of_element_located((By.ID, "message-composer"))  # 입력창 로드 대기
    )

    yield driver
    time.sleep(5)
    driver.quit()