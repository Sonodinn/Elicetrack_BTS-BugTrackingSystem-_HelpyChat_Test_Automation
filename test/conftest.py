import json
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

CHAT_URL = "https://qatrack.elice.io/ai-helpy-chat"

@pytest.fixture(scope="session")
def driver():
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.get(CHAT_URL)
    driver.implicitly_wait(5)

    # ---- 자동 로그인 쿠키 적용 ----
    try:
        with open("cookies.json", "r") as f:
            cookies = json.load(f)
            for cookie in cookies:
                driver.add_cookie(cookie)
        driver.refresh()
        print("✅ 자동 로그인 적용 완료")
    except:
        print("⚠ 쿠키 없음 → save_cookies.py 먼저 실행 필요")

    yield driver

    # 브라우저 종료는 테스트 끝난 후 한 번만
    input("\n⏸ 테스트 모두 종료됨. 브라우저 유지 중... 닫으려면 Enter\n")
    driver.quit()
