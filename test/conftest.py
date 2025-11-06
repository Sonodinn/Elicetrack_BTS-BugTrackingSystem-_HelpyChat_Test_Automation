import pytest
from selenium import webdriver
import chromedriver_autoinstaller
import time

@pytest.fixture(scope="session")
def driver():
    # ChromeDriver 자동 설치
    chromedriver_autoinstaller.install()

    # 브라우저 실행
    driver = webdriver.Chrome()
    driver.maximize_window()

    # 테스트 페이지 접속
    driver.get("https://qatrack.elice.io/ai-helpy-chat")
    time.sleep(3)  # 로딩 대기

    # 테스트 함수들에게 driver 제공
    yield driver

    # 테스트 종료 후 브라우저 닫기
    driver.quit()
