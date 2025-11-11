import time
import pytest
from selenium import webdriver
from src.pages.login_page import LoginPage
from src.pages.main_page import MainPage
import time

@pytest.fixture(scope="class")
def browser():
    ## 함수 실행시에 새로운 브라우저 불러옵니다.

    driver = webdriver.Chrome()
    driver.implicitly_wait(5)

    yield driver

    time.sleep(5)

    driver.quit()

@pytest.fixture(scope="class")
def driver_browser(browser):
    login_page = LoginPage(browser)
    
<<<<<<< HEAD:conftest_temp2.py
    # 2. 로그인 수행
    login_page.login()
    # 3. 로그인 완료된 WebDriver 인스턴스를 테스트 함수에 전달
    yield browser
    time.sleep(1)
=======
    main_page_instance = login_page.login()

    assert main_page_instance.page_load(), "❌ 로그인 후 메인 페이지 로드 실패."
    
    
    yield browser



    
    
>>>>>>> origin/SWJ:conftest.py
