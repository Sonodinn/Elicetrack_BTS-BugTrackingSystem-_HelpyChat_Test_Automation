from selenium.webdriver.common.by import By
import time

def test_TC102(driver):
    time.sleep(3)

    like_button = driver.find_element(By.CSS_SELECTOR, ".feedback-like-button")
    like_button.click()
    time.sleep(1)

    assert "active" in like_button.get_attribute("class")
