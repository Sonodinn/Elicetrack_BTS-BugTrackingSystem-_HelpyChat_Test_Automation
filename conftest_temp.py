import pytest
import time
import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture(scope="session")
def browser():

    options = webdriver.ChromeOptions()
    options.add_experimental_option("detach", True)

    # if os.getenv("HEADLESS", "false").lower() == "true":
    #     options.add_argument("--headless=new")

    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(5)

    driver.get("https://qaproject.elice.io/ai-helpy-chat")

    email_input = WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.NAME, "loginId"))
    )
    email_input.send_keys("team1@elice.com")

    pw_input = driver.find_element(By.NAME, "password")
    pw_input.send_keys("team1elice!@")

    login_btn = driver.find_element(By.XPATH, '//*[@id=":r3:"]')
    login_btn.click()

    WebDriverWait(driver, 30).until(EC.url_contains("ai-helpy-chat"))
    time.sleep(3)

    yield driver 

    driver.quit()
