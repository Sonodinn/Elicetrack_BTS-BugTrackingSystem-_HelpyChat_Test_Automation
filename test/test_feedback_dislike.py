# test/test_feedback_dislike.py
from selenium.webdriver.common.by import By
import time


def test_feedback_dislike(driver):
    # 최근 응답 메시지 선택
    time.sleep(2)
    last_bot_msg = driver.find_elements(By.CLASS_NAME, "chat-message")[-1]

    # 싫어요 버튼 클릭
    dislike_button = last_bot_msg.find_element(By.XPATH, './/button[contains(@aria-label, "싫어요")]')
    dislike_button.click()
    time.sleep(2)

    # 버튼에 부정 피드백 상태가 반영되었는지 확인
    assert "active" in dislike_button.get_attribute("class")
