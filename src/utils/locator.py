from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.remote.webdriver import WebDriver


HOME_TEXT = (By.CSS_SELECTOR, "[class*='leading-7']")
PLUS_BTN = (By.CSS_SELECTOR, "[data-testid='plusIcon']")
PLUS_BTN = (By.CSS_SELECTOR, "[data-testid='plusIcon']") #새 대화 + 버튼
NEWCHAT_BTN = (By.XPATH, "//span[text()='새 대화']")
SEARCH_BTN = (By.XPATH, "//span[text()='검색']")
AGENT_BTN = (By.XPATH, "//span[text()='Agent Explorer']")
OPTION_BTN = (By.CSS_SELECTOR, "[data-testid='gearIcon']")
BARS_BTN = (By.CSS_SELECTOR, "[data-testid='barsIcon']")
PROFILE_BTN = (By.CSS_SELECTOR, "[class*='MuiAvatar']")
ACCOUNT_MGMT = (By.CSS_SELECTOR ,"a[href*='accounts']")
CREDIT_LINK = (By.CSS_SELECTOR, "a[href*='credit']")
CREDIT_BTN_KR = (By.XPATH, "//a[contains(., '크레딧')]")
CREDIT_BTN_ENG = (By.XPATH, "//a[contains(., 'Credit')]")
CREDIT_BTN_JP = (By.XPATH, "//a[contains(., 'クレジット')]")
CREDIT_BTN_TH = (By.XPATH, "//a[contains(., 'เครดิต')]")
LANGUAGES_BTN = (By.CSS_SELECTOR, "[data-menu-id='locale_setting']")
LANGUAGES_KR = (By.XPATH, "//p[text()='한국어(대한민국)']")
LANGUAGES_ENG = (By.XPATH, "//p[text()='American English']")
LANGUAGES_JP = (By.XPATH, "//p[text()='日本語 (日本)']")
LANGUAGES_TH = (By.XPATH, "//p[text()='ไทย (ไทย)']")
CS_CONTAINER = (By.ID, "ch-plugin-script-iframe")
CS_BTN = (By.XPATH, "//p[text()='고객 센터']")
CS_X_BTN = (By.CSS_SELECTOR, "[data-ch-testid='launcher']")
CS_CARD = (By.CSS_SELECTOR, "[class*='HomeCard']")
LOGOUT_BTN = (By.XPATH, "//p[text()='로그아웃']")
ACCOUNT_INFO_BTN = (By.CSS_SELECTOR, 'a[href*="/members/account"]')
ACCOUNT_ORG_BTN = (By.XPATH, "//a[text()='내 기관']")
ALL_INFO_EDIT_BUTTONS = (By.XPATH, "//table//button[./svg[@data-testid='EditOutlinedIcon']]")
# NAME_EDIT_BTN = (By.XPATH, "//td[text()='이름']/following-sibling::td//button")
# EMAIL_EDIT_BTN = (By.XPATH, "//td[text()='이메일']/following-sibling::td//button")
# PASSWORD_EDIT_BTN = (By.XPATH, "//td[text()='비밀번호']/following-sibling::td//button")
LOGIN_LOGO_IMG = (By.XPATH, "//img[@alt='header_logo']")
LOGIN_EMAIL_FORM = (By.NAME, "loginID")
LOGIN_PW_FORM = (By.NAME, "password")
LOGIN_BTN = (By.ID, ":r3:")
LOGIN_KAKAO = (By.XPATH, "//tagname[aria-label@='kakao']")
LOGIN_SHOW_MORE = (By.XPATH, "//p[text()='Show more']")
ACCOUNT_SIGNUP_BTN = (By.CSS_SELECTOR, "a[href*='/accounts/signup?']")
LANGUAGES_BTN = (By.XPATH, "//span[text()='언어 설정']")
HOME_TEXT = (By.CSS_SELECTOR, "[class*='leading-7']")
LANGUAGES_KR = (By.XPATH, "//p[text()='한국어(대한민국)']")

CHAT_TEXTAREA = (By.CSS_SELECTOR, 'textarea[placeholder="메시지를 입력하세요..." ]') #새 대화 메시지 입력 영역
CHAT_SEND_BTN = (By.ID, "chat-submit") # 새 대화 메시지 전송 버튼
HIDDEN_X_BTN = (By.CSS_SELECTOR, "[data-testid='xmarkIcon']") # 채팅 고급기능 취소 버튼
