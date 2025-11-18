import pytest
import time
import os
import logging
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from datetime import datetime
from selenium import webdriver
from src.pages.login_page import LoginPage
from src.pages.main_page import MainPage
from src.pages.chat_plus_page import ChatPlusPage
from src.utils import locator
from selenium.webdriver.chrome.options import Options

ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
REPORTS_DIR = os.path.join(ROOT_DIR, "reports")
LOGS_DIR = os.path.join(REPORTS_DIR, "logs")
SCREENSHOTS_DIR = os.path.join(REPORTS_DIR, "screenshots")

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)


@pytest.fixture(scope="class")
def browser():
    # ## 함수 실행시에 새로운 브라우저 불러옵니다.
    chrome_options = Options()
    is_ci_mode = os.environ.get("CI_MODE") == "true"
    
    if is_ci_mode:
        print("CI환경에서 테스트 실행")
        chrome_options.add_argument("--headless=new") 
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--window-size=1920,1080")
        chrome_options.add_argument("--disable-gpu")
        chrome_options.page_load_strategy = 'eager'
    else:
        # 로컬 전체화면
        chrome_options.add_argument("--start-maximized")
        chrome_options.add_argument("--start-fullscreen")
    
    driver = webdriver.Chrome(options=chrome_options)
    driver.set_window_position(0, 0)
    driver.set_window_size(1920, 1080)

    yield driver
    driver.quit()

@pytest.fixture(scope="class")
def driver_browser(browser, request):
    if getattr(request.cls, 'skip_test', False):
        browser.get("https://accounts.elice.io/accounts")
        print("'skip_test' 플래그 확인: 자동 로그인 픽스쳐를 건너뜁니다.")
        try:
            WebDriverWait(browser, 20).until(
                EC.presence_of_element_located(locator.LOGIN_EMAIL_FORM) 
            )
            print("DEBUG: 로그인 페이지 핵심 요소(이메일 폼) 로딩 완료 확인.")
        except Exception as e:
            print(f"경고: 로그인 페이지 로딩 대기 중 Timeout 발생: {e}")
        yield browser
        return # 픽스쳐 종료
    
    login_page = LoginPage(browser)
    
    main_page_instance = login_page.login()

    assert main_page_instance.page_load(), "❌ 로그인 후 메인 페이지 로드 실패."
    
    yield browser

# 로그 작성 픽스쳐
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    

    if report.when == "call" and (report.failed or report.passed):
        ### 경로 없을시 생성
        os.makedirs(SCREENSHOTS_DIR, exist_ok=True)
        os.makedirs(LOGS_DIR, exist_ok=True)

        test_status = "✅ 성공" if report.passed else "❌ 실패"
        test_name = item.name
        test_time = datetime.now().strftime("%y%m%d-%H:%M:%S")
        log_name = f"test_result.log"
        log_src = os.path.join(LOGS_DIR, log_name)
        log_line = f"{test_time} | {test_status} | {test_name}\n"
        
        # if report.failed:
        #     driver = None
        #     try:
        #         driver = item.funcargs.get('browser') or item.funcargs.get('driver_browser')
        #     except Exception:
        #         pass
            
        #     if driver:
        #         screenshot_name = f"{test_name}_{test_time}.png"
        #         screenshot_src = os.path.join(SCREENSHOTS_DIR, screenshot_name)
                
        #         try:
        #             driver.save_screenshot(screenshot_src)
        #             print(f"\n❌테스트 실패, 스크린샷 저장 : {screenshot_src}")
                
        #         except Exception as e:
        #             print(f"\n오류로 인한 스크린샷 저장 실패:{e}")
        
        try:
            with open(log_src, "a", encoding="utf-8") as f:
                f.write(log_line)
            print(f"[로그 저장] {log_line.strip()}")
        except Exception as e:
            print(f"로그 파일 저장 실패: {e}")

@pytest.fixture
def chat_plus_page(driver_browser):
    return ChatPlusPage(driver_browser)


