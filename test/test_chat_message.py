from selenium.webdriver.common.by import By


def test_TC91(driver):
    driver.get(CHAT_URL)

    message = "테스트 메시지 TC91"

    msg_input = driver.find_element(By.ID, "message-input")
    send_button = driver.find_element(By.ID, "send-button")

    msg_input.send_keys(message)
    send_button.click()

    last_message = driver.find_element(By.CSS_SELECTOR, ".message-text:last-child").text
    assert message in last_message

def test_TC91(driver):
    driver.get(CHAT_URL)

