import pytest
from selenium import webdriver

@pytest.fixture(scope="function")
def browser():
    ## 함수 실행시에 새로운 브라우저 불러옵니다.

    driver = webdriver.Chrome()
    driver.implicitly_wait(5)

    yield driver

    driver.quit()
