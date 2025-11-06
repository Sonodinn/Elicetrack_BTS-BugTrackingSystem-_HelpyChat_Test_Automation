from selenium.webdriver.common.by import By


def test_TC102(driver):
    driver.get(CHAT_URL)

    messages = ["첫 번째 메시지", "두 번째 메시지", "세 번째 메시지"]

    msg_input = driver.find_element(By.ID, "message-input")
    send_button = driver.find_element(By.ID, "send-button")

    for text in messages:
        msg_input.send_keys(text)
        send_button.click()

    last_message = driver.find_element(By.CSS_SELECTOR, ".message-text:last-child").text
    assert messages[-1] in last_message

def test_TC91(driver):
    driver.get(CHAT_URL)