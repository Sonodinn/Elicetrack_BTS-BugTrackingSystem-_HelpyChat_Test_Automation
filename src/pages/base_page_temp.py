# src/pages/base_page.py
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.common.by import By
import time

class BasePageTemp:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def _normalize_locator(self, locator):
        by, value = locator
        if isinstance(by, str) and by.startswith("By."):
            by = getattr(By, by.split(".")[1])
        return (by, value)

    def click(self, locator):
        locator = self._normalize_locator(locator)
        el = self.wait.until(EC.element_to_be_clickable(locator))
        try:
            el.click()
        except Exception:
            self.driver.execute_script("arguments[0].dispatchEvent(new MouseEvent('click', {bubbles: true}))", el)

        return el

    def find(self, locator):
        locator = self._normalize_locator(locator)
        return self.wait.until(EC.presence_of_element_located(locator))

    def finds(self, locator):
        locator = self._normalize_locator(locator)
        return self.driver.find_elements(*locator)

    def retry(self, func, retries=3, interval=0.3):
        for _ in range(retries):
            try:
                return func()
            except StaleElementReferenceException:
                time.sleep(interval)
        return func()
