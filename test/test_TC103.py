from selenium.webdriver.common.by import By
import time

def test_TC103(driver):
    time.sleep(3)

    dislike_button = driver.find_element(By.CSS_SELECTOR, ".feedback-dislike-button")
    dislike_button.click()
    time.sleep(1)

    assert "active" in dislike_button.get_attribute("class")
