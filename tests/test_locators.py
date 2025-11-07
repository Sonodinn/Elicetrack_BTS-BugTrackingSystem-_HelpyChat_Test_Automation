import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from src.utils import locator

class TestLocators:
    def test_all_locators(self, driver_browser):
        driver = driver_browser
        wait = WebDriverWait(driver, 10)

        locator_list = []

        for name, value in locator.__dict__.items():
            if isinstance(value, tuple) and isinstance (value[0], str) and value[0] in dir(By):
                locator_list.append((name, value))
        
        if not locator_list:
            pytest.fail("로케이터 찾지 못함.")
        
        wrong_locators = []

        for name, locators in locator_list:
            try:
                wait.until(EC.presence_of_element_located(locators))
                print(f"{name} locator 찾기 완료")
            except:
                wrong_locators.append(name)
        
        assert not wrong_locators, (f"{', '.join(wrong_locators)}를 찾을 수 없습니다.")
        print("모든 요소가 존재합니다.")