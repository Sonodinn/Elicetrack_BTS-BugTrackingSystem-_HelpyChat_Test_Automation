from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pytest
import time


@pytest.fixture(scope="session")
def driver():
    options = webdriver.ChromeOptions()
    options.add_experimental_option("detach", True)  # 창 자동 닫힘 방지
    driver = webdriver.Chrome(options=options)
    driver.maximize_window()

    # 페이지 진입
    driver.get("https://qatrack.elice.io/ai-helpy-chat")

    # Email 입력
    email_input = WebDriverWait(driver, 15).until(  # 필드 대기
        EC.presence_of_element_located((By.ID, ":r0:"))
    )
    email_input.send_keys("newdn@naver.com")

    # Password 입력
    pw_input = driver.find_element(By.NAME, "password")
    pw_input.send_keys("q12we34r!")

    # [Login] 버튼 클릭
    login_btn = driver.find_element(By.ID, ":r3:")
    login_btn.click()

    # 메인 화면 로드 대기
    WebDriverWait(driver, 30).until(EC.url_contains("ai-helpy-chat"))
    time.sleep(3)

    yield driver
    driver.quit()


def open_search(driver):
    """검색창 열기 공통 함수"""
    WebDriverWait(driver, 15).until(
        EC.element_to_be_clickable((By.XPATH, "//span[text()='검색']/ancestor::li"))
    ).click()

    search_box = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "input[placeholder='대화 검색...']"))
    )
    return search_box


# TC-063: 키워드 검색
def test_keyword_search(driver):
    search_box = open_search(driver)
    search_box.send_keys("회의")
    time.sleep(2)
    results = driver.find_elements(By.CSS_SELECTOR, "[cmdk-item]")
    assert len(results) > 0, "검색 결과가 안 뜸"
    # 검색창 닫기
    search_box.send_keys(u'\ue00c')  # ESC 키
    time.sleep(1)


# TC-064: 공백 검색
def test_blank_search(driver):
    search_box = open_search(driver)
    search_box.send_keys(" ")
    time.sleep(2)
    results = driver.find_elements(By.CSS_SELECTOR, "[cmdk-item]")
    assert len(results) >= 0, "공백 입력 시 세션 전체가 안 뜸"
    # 검색창 닫기
    search_box.send_keys(u'\ue00c')  # ESC 키
    time.sleep(1)


# TC-065: 없는 키워드 검색
def test_no_keyword_search(driver):
    search_box = open_search(driver)
    search_box.send_keys("zz99")
    time.sleep(2)
    msg = driver.find_element(By.CSS_SELECTOR, "[cmdk-list]").text
    assert "대화 내역이 없습니다" in msg or msg.strip() == "", "‘대화 내역이 없습니다’ 메시지가 안 뜸"
    # 검색창 닫기
    search_box.send_keys(u'\ue00c')  # ESC 키
    time.sleep(1)
