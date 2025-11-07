import pytest
from selenium import webdriver
from src.pages.login_page import LoginPage
import time

@pytest.fixture(scope="function")
def browser():
    ## 함수 실행시에 새로운 브라우저 불러옵니다.

    driver = webdriver.Chrome()
    driver.implicitly_wait(5)

    yield driver
    
    time.sleep(5)

    driver.quit()

@pytest.fixture(scope="function")
def driver(browser):
    login_page = LoginPage(browser)
    
    # 2. 로그인 수행
    login_page.login()
    
    # 3. 로그인 완료된 WebDriver 인스턴스를 테스트 함수에 전달
    yield browser
    
    
