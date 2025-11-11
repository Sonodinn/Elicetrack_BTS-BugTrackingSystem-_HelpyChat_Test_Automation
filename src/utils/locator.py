from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.remote.webdriver import WebDriver


PLUS_BTN = (By.CSS_SELECTOR, "[data-testid='plusIcon']") #새 대화 + 버튼
NEWCHAT_BTN = (By.XPATH, "//span[text()='새 대화']")
SEARCH_BTN = (By.XPATH, "//span[text()='검색']")
AGENT_BTN = (By.XPATH, "//span[text()='Agent Explorer']")
OPTION_BTN = (By.CSS_SELECTOR, "[data-testid='gearIcon']")
BARS_BTN = (By.CSS_SELECTOR, "[data-testid='barsIcon']")
PROFILE_BTN = (By.CSS_SELECTOR, "[class*='MuiAvatar']")
CREDIT_BTN_KR = (By.XPATH, "//a[contains(., '크레딧')]")
LANGUAGES_BTN = (By.XPATH, "//span[text()='언어 설정']")
HOME_TEXT = (By.CSS_SELECTOR, "[class*='leading-7']")
LANGUAGES_KR = (By.XPATH, "//p[text()='한국어(대한민국)']")

CHAT_TEXTAREA = (By.CSS_SELECTOR, 'textarea[placeholder="메시지를 입력하세요..." ]') #새 대화 메시지 입력 영역
CHAT_SEND_BTN = (By.ID, "chat-submit") # 새 대화 메시지 전송 버튼
HIDDEN_X_BTN = (By.CSS_SELECTOR, "[data-testid='xmarkIcon']") # 채팅 고급기능 취소 버튼