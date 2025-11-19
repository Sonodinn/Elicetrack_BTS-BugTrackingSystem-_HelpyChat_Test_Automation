from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, StaleElementReferenceException
from selenium.common.exceptions import (
    StaleElementReferenceException,
    ElementClickInterceptedException,
    ElementNotInteractableException
)
import time
from typing import Tuple, List, Any

class BasePage:

    def __init__(self, driver, timeout=30):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)
    
    def _get_wait_object(self, timeout):
        return WebDriverWait(self.driver, timeout) if timeout else self.wait

    def wait_presence(self, by_locator, timeout=None):
        wait = self._get_wait_object(timeout)
        return wait.until(EC.presence_of_element_located(by_locator))

    def wait_all_presence(self, by_locator, timeout=None):
        wait = self._get_wait_object(timeout)
        return wait.until(EC.presence_of_all_elements_located(by_locator))

    def wait_clickable(self, by_locator, timeout=None):
        wait = self._get_wait_object(timeout)
        return wait.until(EC.element_to_be_clickable(by_locator))

    def wait_visibility_element(self, by_locator, timeout=None):
        wait = self._get_wait_object(timeout)
        return wait.until(EC.visibility_of_element_located(by_locator))

    def wait_visibility_all_element(self, by_locator, timeout=None):
        wait = self._get_wait_object(timeout)
        return wait.until(EC.visibility_of_all_elements_located(by_locator))

    def wait_attrb_include(self, by_locator, attribute: str, timeout=None):
        wait = self._get_wait_object(timeout)
        return wait.until(EC.element_attribute_to_include(by_locator, attribute))
    
    def wait_text_in_attribute(self, by_locator, attribute1: str, attribute2: str, timeout=None):
        wait = self._get_wait_object(timeout)
        return wait.until(EC.text_to_be_present_in_element_attribute(by_locator, attribute1, attribute2))

    def wait_frame_and_switch(self, by_frame, timeout=None):
        wait = self._get_wait_object(timeout)
        return wait.until(EC.frame_to_be_available_and_switch_to_it(by_frame))

    def wait_new_window_opened(self, originale_handles, timeout=None):
        wait = self._get_wait_object(timeout)
        return wait.until(EC.new_window_is_opened(originale_handles))

    def wait_alert(self, timeout=None):
        wait = self._get_wait_object(timeout)
        return wait.until(EC.alert_is_present())

    def wait_text_in_element(self, by_locator, text: str, timeout=None):
        wait = self._get_wait_object(timeout)
        return wait.until(EC.text_to_be_present_in_element(by_locator, text))

    def wait_text_in_element_value(self, by_locator, value_: str, timeout=None):
        wait = self._get_wait_object(timeout)
        return wait.until(EC.text_to_be_present_in_element_value(by_locator, value_))
    
    def wait_url_contains(self, by_url: str, timeout=None):
        wait = self._get_wait_object(timeout)
        return wait.until(EC.url_contains(by_url))

    def wait_invisibility_element(self, by_locator, timeout=None):
        wait = self._get_wait_object(timeout)
        return wait.until(EC.invisibility_of_element_located(by_locator))
    
    def find_element(self, by_locator):
        return self.driver.find_element(*by_locator)
    
    def find_elements(self, by_locator):
        return self.driver.find_elements(*by_locator)
    
    def wait_dom_stable(self, timeout=3, interval=0.1):
        wait = WebDriverWait(self.driver, timeout, poll_frequency=interval)

        wait.until(lambda d: d.execute_script(
            "return document.readyState") == "complete")

        last = None
        for _ in range(5):
            current = self.driver.execute_script(
                "return document.body.innerHTML.length")

            if last is not None and current == last:
                return True

            last = current
            wait.until(lambda d: True)  # interval만큼 대기

        return True
    
    def click_stale_safe(self, by_locator, attempts=8, timeout=6):
        end = time.time() + timeout

        for attempt in range(attempts):
            try:
                self.wait_dom_stable()

                # clickable → svg 잘못 잡는 문제 해결: element_to_be_clickable은 tag 제한 없음
                # 따라서 svg 잡히면 부모 button으로 올림
                element = self.wait_clickable(by_locator)
                
                # SVG라면 부모 button 찾기
                if element.tag_name.lower() == "svg":
                    element = element.find_element(By.XPATH, "./ancestor::button[1]")

                # 스크롤 중앙
                self.driver.execute_script(
                    "arguments[0].scrollIntoView({block: 'center'});", element
                )

                try:
                    element.click()
                    return True

                except ElementClickInterceptedException:
                    # overlay 가능성 → overlay 사라질 때까지 대기
                    if time.time() > end:
                        raise
                    
                    time.sleep(0.4)
                    # 재시도
                    continue

                except ElementNotInteractableException:
                    # JS click fallback
                    self.driver.execute_script("arguments[0].click();", element)
                    return True

            except StaleElementReferenceException:
                if attempt == attempts - 1:
                    raise
                time.sleep(0.3)
                continue

    
    def get_stale_safe_texts(driver: Any, locator: Tuple, attempts: int=3, timeout: int=5) -> List[str]:
        for i in range(attempts):
            try:
                def find_elements_safe(d, loc):
                    elements = d.find_elements(loc)
                    return elements if elements else False

                header_elements = WebDriverWait(driver, timeout).until(
                    lambda d: find_elements_safe(d, locator)
                )

                actual_headers = [e.text.strip() for e in header_elements if e.text.strip()]
                return actual_headers
            
            except StaleElementReferenceException:
                if i < attempts - 1:
                    print(f"텍스트 추출 중 Stale Element 발생 {i + 1}/{attempts} 재시도.")
                    try:
                        WebDriverWait(driver, 0.1).until(lambda d: False)
                    except:
                        pass
                else:
                    raise
            except Exception as e:
                if i == attempts - 1:
                    raise e
                continue

        return []
        
    
