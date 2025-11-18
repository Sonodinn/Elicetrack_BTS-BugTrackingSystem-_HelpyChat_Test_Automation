from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from src.pages.base_page import BasePage
from src.utils import locator
import platform


class ChatPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def find(self, locator):
        return self.driver.find_element(*locator)

    def finds(self, locator):
        return self.driver.find_elements(*locator)

    def safe_click(self, el):
        try:
            el.click()
        except:
            self.driver.execute_script(
                "arguments[0].dispatchEvent(new MouseEvent('click', {bubbles:true}))",
                el
            )

    def select_all_key(self):
        return Keys.COMMAND if platform.system() == "Darwin" else Keys.CONTROL

    def open_first_session(self):
        new_btn = self.wait.until(EC.element_to_be_clickable(locator.NEWCHAT_BTN))
        self.safe_click(new_btn)

        self.wait.until(EC.presence_of_element_located(locator.HISTORY_LIST))

        first = self.wait.until(EC.element_to_be_clickable(locator.HISTORY_ITEM))
        self.safe_click(first)

    def get_last_bubble(self):
        return self.wait.until(EC.presence_of_element_located(locator.LAST_BUBBLE))

    def get_last_message(self):
        return self.get_last_bubble().text.strip()

    def last_message_contains(self, text):
        self.wait.until(EC.text_to_be_present_in_element(locator.LAST_BUBBLE, text))
        return True

    def open_edit_mode(self):
        last = self.get_last_bubble()
        ActionChains(self.driver).move_to_element(last).perform()

        edit_btn = self.wait.until(EC.presence_of_element_located(locator.EDIT_ICON))

        self.driver.execute_script(
            "arguments[0].style.visibility='visible'; arguments[0].style.display='block';",
            edit_btn
        )
        self.safe_click(edit_btn)

        self.wait.until(EC.visibility_of_element_located(locator.EDIT_TEXTAREA))

    def input_edit_text(self, text):
        box = self.wait.until(EC.presence_of_element_located(locator.EDIT_TEXTAREA))
        box.send_keys(text)

    def set_edit_text(self, text):
        key = self.select_all_key()
        box = self.wait.until(EC.presence_of_element_located(locator.EDIT_TEXTAREA))
        box.send_keys(key, "a")
        box.send_keys(Keys.DELETE)
        box.send_keys(text)

    def cancel_edit(self):
        cancel_btn = self.wait.until(EC.element_to_be_clickable(locator.EDIT_CANCEL_BTN))
        self.safe_click(cancel_btn)
        self.wait.until(EC.invisibility_of_element_located(locator.EDIT_TEXTAREA))

    def confirm_edit(self):
        confirm_btn = self.wait.until(EC.element_to_be_clickable(locator.EDIT_CONFIRM_BTN))
        self.safe_click(confirm_btn)
        self.wait.until(EC.invisibility_of_element_located(locator.EDIT_TEXTAREA))

    def is_edit_mode(self):
        try:
            box = self.driver.find_element(*locator.EDIT_TEXTAREA)
            return box.is_displayed()
        except:
            return False
