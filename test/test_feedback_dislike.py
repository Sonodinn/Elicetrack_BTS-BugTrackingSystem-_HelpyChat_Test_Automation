from selenium.webdriver.common.by import By


def test_TC103(driver):
    driver.get(CHAT_URL)

    msg_input = driver.find_element(By.ID, "message-input")
    send_button = driver.find_element(By.ID, "send-button")

    msg_input.clear()
    send_button.click()

    last_message = driver.find_elements(By.CSS_SELECTOR, ".message-text:last-child")
    assert last_message != ""  

def test_TC91(driver):
    driver.get(CHAT_URL)