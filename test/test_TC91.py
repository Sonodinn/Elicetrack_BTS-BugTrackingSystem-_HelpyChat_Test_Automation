from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

def test_TC91(driver):
    chat_input = driver.find_element(By.CSS_SELECTOR, "textarea")
    chat_input.send_keys("안녕하세요")
    time.sleep(1)
    chat_input.send_keys(Keys.ENTER)
    time.sleep(3)

    messages = driver.find_elements(By.CSS_SELECTOR, ".message-text")
    assert "안녕하세요" in messages[-1].text
