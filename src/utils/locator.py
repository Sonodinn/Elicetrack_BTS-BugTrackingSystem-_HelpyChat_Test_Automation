from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.remote.webdriver import WebDriver

# 기본 UI
HOME_TEXT = (By.CSS_SELECTOR, "[class*='leading-7']")
NEWCHAT_BTN = (By.CSS_SELECTOR, "svg[data-icon='pen-to-square']") # (By.XPATH, "//span[text()='새 대화']")
SEARCH_BTN = (By.CSS_SELECTOR, "svg[data-icon='magnifying-glass']") # (By.XPATH, "//span[text()='검색']")
MENU_COLLAPSE = (By.CSS_SELECTOR, "[data-testid='arrow-left-to-lineIcon']") # 메뉴 접기 버튼
AGENT_BTN = (By.XPATH, "//span[text()='Agent Explorer']")
OPTION_BTN = (By.CSS_SELECTOR, "[data-testid='gearIcon']")
BARS_BTN = (By.CSS_SELECTOR, "[data-testid='barsIcon']")
PROFILE_BTN = (By.CSS_SELECTOR, "[class*='MuiAvatar']")

# 계정
ACCOUNT_MGMT = (By.CSS_SELECTOR,"a[href*='accounts']")
ACCOUNT_INFO_BTN = (By.CSS_SELECTOR, 'a[href*="/members/account"]')
ACCOUNT_ORG_BTN = (By.XPATH, "//a[text()='내 기관']")
ALL_INFO_EDIT_BUTTONS = (By.XPATH, "//table//button[./svg[@data-testid='EditOutlinedIcon']]")
PROMOTION_BTN_OFF = (By.CSS_SELECTOR, 'input[value="false"][class*="input MuiSwitch"]')
PROMOTION_BTN_ON = (By.CSS_SELECTOR, 'input[value="true"][class*="input MuiSwitch"]')
WITHDRAW_BUTTON = (By.CSS_SELECTOR, 'button.MuiButton-outlinedError.MuiButton-sizeSmall')
LANGUAGE_PREFERENCE_BTN = (By.ID, "mui-component-select-locale")
LANGUAGE_PREFERENCE_KR = (By.CSS_SELECTOR, "[data-value='ko-KR']")
LANGUAGE_PREFERENCE_ENG = (By.CSS_SELECTOR, "[data-value='en-US']")
LANGUAGE_PREFERENCE_TH = (By.CSS_SELECTOR, "[data-value='th-TH']")
LANGUAGE_PREFERENCE_JP = (By.CSS_SELECTOR, "[data-value='ja-JP']")
NAME_EDIT_CONFIRM = (By.XPATH, "//button[text()='완료']")
DIGITAL_CERTI_CLOSE = (By.CSS_SELECTOR, "a.btnCancel[href*='close']")
DIGITAL_CERTI_CLOSE2 = (By.XPATH, "//a[text()='닫기']")
PATMENTS_BTN = (By.CSS_SELECTOR, "[href*='payments']")


# NAME_EDIT_BTN = (By.XPATH, "//td[text()='이름']/following-sibling::td//button")
# EMAIL_EDIT_BTN = (By.XPATH, "//td[text()='이메일']/following-sibling::td//button")
# PASSWORD_EDIT_BTN = (By.XPATH, "//td[text()='비밀번호']/following-sibling::td//button")

# 크레딧
CREDIT_LINK = (By.CSS_SELECTOR, "a[href*='credit']")
CREDIT_BTN_KR = (By.XPATH, "//a[contains(., '크레딧')]")
CREDIT_BTN_ENG = (By.XPATH, "//a[contains(., 'Credit')]")
CREDIT_BTN_JP = (By.XPATH, "//a[contains(., 'クレジット')]")
CREDIT_BTN_TH = (By.XPATH, "//a[contains(., 'เครดิต')]")

# 언어
LANGUAGES_BTN = (By.CSS_SELECTOR, "[data-menu-id='locale_setting']") # LANGUAGES_BTN = (By.XPATH, "//span[text()='언어 설정']")
LANGUAGES_KR = (By.XPATH, "//p[text()='한국어(대한민국)']")
LANGUAGES_ENG = (By.XPATH, "//p[text()='American English']")
LANGUAGES_JP = (By.XPATH, "//p[text()='日本語 (日本)']")
LANGUAGES_TH = (By.XPATH, "//p[text()='ไทย (ไทย)']")

# 고객 센터
CS_CONTAINER = (By.ID, "ch-plugin-script-iframe")
CS_BTN = (By.XPATH, "//p[text()='고객 센터']")
CS_X_BTN = (By.CSS_SELECTOR, "div[data-ch-testid='minimize-button']")
CS_CARD = (By.CSS_SELECTOR, "a[class*='Homestyled_']")
CS_CHAT_BTN = (By.CSS_SELECTOR, "a[data-ch-testid='new-chat-button']")
CS_HEADER = (By.CSS_SELECTOR, "[class*='HomeHeaderstyled_']")
CS_MESSAGE_FORM = (By.ID, "message_input")
LOGOUT_BTN = (By.XPATH, "//p[text()='로그아웃']")
LOGIN_LOGO_IMG = (By.CSS_SELECTOR, "[alt='header_logo']")
LOGIN_EMAIL_FORM = (By.CSS_SELECTOR, "[placeholder='Email']")
LOGIN_PW_FORM = (By.CSS_SELECTOR, "[id*='PasswordTextField']")
LOGIN_BTN = (By.XPATH, "//button[text()='Login']")
LOGIN_KAKAO = (By.CSS_SELECTOR, "[aria-label='Kakao']")
LOGIN_SHOW_MORE = (By.XPATH, "//p[text()='Show more']")
ACCOUNT_SIGNUP_BTN = (By.CSS_SELECTOR, "a[href*='/accounts/signup']")
SIGNUP_KAKAO_BTN = (By.XPATH, "//button[@aria-label='Kakao']")
SIGNUP_EMAIL_BTN = (By.XPATH, "//button[text()='Create account with email']")
SIGNUP_LOGIN_BTN = (By.LINK_TEXT, "Login")
USAGE_LINK = (By.CSS_SELECTOR, "a[role='menuitem'][href*='cloud/usage]")
ADMIN_ORG_LINK = (By.CSS_SELECTOR, "a[href*='admin/org']")
ADMIN_ORG_INVOICE = (By.CSS_SELECTOR, "a[href*='admin/org/billing/payments/invoice']")
ADMIN_ORG_BILLING = (By.CSS_SELECTOR, "a[href*='admin/org/billing/payments/method']")
ADMIN_ORG_CREDIT = (By.CSS_SELECTOR, "a[href*='admin/org/billing/payments/credit']")
INVOICE_BOX = (By.CSS_SELECTOR, ".MuiPaper-root.MuiPaper-elevation.MuiPaper-rounded.MuiPaper-elevation0.MuiCard-root")


AC_EDIT_BTN = (By.CSS_SELECTOR, "[data-testid='EditOutlinedIcon']")
PROFILE_DROPDOWN = (By.CSS_SELECTOR, "[class*='MuiMenu-paper']")

# 채팅
PLUS_BTN = (By.CSS_SELECTOR, "[data-testid='plusIcon']") # 새 대화 + 버튼
CHAT_TEXTAREA = (By.CSS_SELECTOR, 'textarea[placeholder="메시지를 입력하세요..." ]') #새 대화 메시지 입력 영역
CHAT_SEND_BTN = (By.ID, "chat-submit") # 새 대화 메시지 전송 버튼
HIDDEN_X_BTN = (By.CSS_SELECTOR, "[data-testid='xmarkIcon']") # 채팅 고급기능 취소 버튼

# 히스토리
HISTORY_LIST = (By.CSS_SELECTOR, "[data-testid='virtuoso-item-list']")
HISTORY_ITEM = (By.CSS_SELECTOR, "[data-testid='virtuoso-item-list'] > a")
HISTORY_ITEM_TITLE = (By.CSS_SELECTOR, "[data-testid='virtuoso-item-list'] > a p")
SCROLL_CANDIDATES = (By.CSS_SELECTOR, "div.flex.flex-col.flex-grow.overflow-y-auto")
SEARCH_RESULT_ITEM = (By.CSS_SELECTOR, "[cmdk-item]")
SEARCH_RESULT_EMPTY = (By.CSS_SELECTOR, "[cmdk-empty]")
MENU_RENAME_ITEM = (By.CSS_SELECTOR, "li[role='menuitem']:has([data-testid='penIcon'])")
MENU_DELETE_ITEM = (By.CSS_SELECTOR, "li[role='menuitem']:has([data-testid='trashIcon'])")

# 에이전트
FIND_AGENT_BUTTON_LOCATOR = (By.CSS_SELECTOR, 'a[href="/ai-helpy-chat/agent"]')
SEARCH_INPUT_SELECTOR = (By.CSS_SELECTOR, 'input[placeholder="AI 에이전트 검색"]')
NO_RESULT_LOCATOR = (By.CSS_SELECTOR, "h6.MuiTypography-subtitle1")
RESULT_TITLE_LOCATOR = (By.CSS_SELECTOR, ".MuiContainer-maxWidthLg .MuiGrid-container .MuiGrid-item p.MuiTypography-body1")
BUILD_LOCATOR = (By.CSS_SELECTOR, 'a[href="/ai-helpy-chat/agent/builder"]')
NAME_LOCATOR = (By.NAME, "name")
DESCRIPTION_LOCATOR = (By.CSS_SELECTOR, 'input[name="description"]')
SYSTEM_PROMPT_LOCATOR = (By.CSS_SELECTOR, 'textarea[name="systemPrompt"]')
CONVERSATION_LOCATOR = (By.CSS_SELECTOR, 'input[name="conversationStarters.0.value"]')
MAKE_BTN_LOCATOR = (By.CSS_SELECTOR, "button.MuiButton-containedPrimary")
SAVE_BTN_LOCATOR = (By.CSS_SELECTOR, 'button[form="publish-setting-form"]')
PREVIEW_TEXT_LOCATOR = (By.CSS_SELECTOR, 'h6.MuiTypography-h6')
CLICK_ORGANIZATION_BTN_LOCATOR = (By.XPATH, "//label[.//p[text()='기관 내 공유']]")
CLICK_PUBLIC_BTN_LOCATOR = (By.XPATH, "//label[.//p[text()='나만 보기']]")
ERROR_NAME_MESSAGE_LOCATOR = (By.XPATH, "//p[text()='이름을 입력해주세요']")
ERROR_SYSTEMPROMPT_MESSAGE_LOCATOR = (By.XPATH, "//p[text()='규칙을 입력해주세요']")
CHAT_START_BUTTON_LOCATOR = (By.XPATH, "//button[text()='채팅 시작하기']") #팝업창에 나오는 '채팅 시작하기'
ALL_SCROLL_CONTAINERS_LOCATOR = (By.CSS_SELECTOR, 'div[data-testid="virtuoso-scroller"]')
RIGHT_CONTENT_CONTAINER = (By.CSS_SELECTOR, 'div.MuiContainer-root.MuiContainer-maxWidthLg')
AGENT_CARD_LOCATOR = (By.XPATH, "//a[.//p[text()='가사로 노래찾기']]")
HAMBURGER_LOCATOR_RELATIVE = (By.XPATH, ".//button[@aria-label='menu']")
EDIT_BUTTON_LOCATOR = (By.XPATH, "//li[contains(., '편집')]")
UPDATE_BTN_LOCATOR = (By.CSS_SELECTOR, "button.MuiButton-containedPrimary")
CANCEL_BUTTON_LOCATOR = (By.XPATH, "//button[text()='취소']")
FINAL_DELETE_BUTTON_LOCATOR = (By.XPATH, "//button[text()='삭제']")
MY_AGENT_LOCATOR = (By.XPATH, "//a[text()='내 에이전트']")
LIST_CONTAINER_LOCATOR = (By.CSS_SELECTOR, "div.MuiContainer-root.MuiContainer-maxWidthLg.css-irgchr")
MY_AGENT_CARD_LOCATOR = (By.CSS_SELECTOR, "a.MuiCard-root")
PEN_BUTTON_LOCATOR = (By.XPATH, "./div[3]/button[1]")
TRASH_BUTTON_LOCATOR = (By.XPATH, "./div[3]/button[2]")
DELETE_BUTTON_LOCATOR = (By.XPATH, "//p[text()='삭제']")
SEARCH_INPUT = (By.CSS_SELECTOR, "input[placeholder='대화 검색...']")

# 기본 채팅
LAST_ELEMENT_LOCATOR = (By.XPATH, '(//div[contains(@class, "overflow-y-auto")])[1]/*[last()]')
CHAT_COPY_LOCATOR = (By.CSS_SELECTOR, "button:has(svg.lucide-copy)") # CHAT_COPY_LOCATOR = (By.XPATH, '//button[./*[name()="svg" and contains(@class, "lucide-copy")]]')
LIKE_BUTTON_LOCATOR = (By.XPATH, '//button[./*[name()="svg" and contains(@class, "lucide-thumbs-up")]]')
CLOSE_BUTTON_LOCATOR = (By.XPATH, '//button[./*[name()="svg" and contains(@class, "lucide-x")]]')
PUSH_BUTTON_LOCATOR = (By.XPATH, "//button[@id='submit-feedback']")
TOAST_SUCCESS_LOCATOR = (By.XPATH, "//li[div/div[text()='피드백이 업데이트되었습니다']]")  
DISLIKE_BUTTON_LOCATOR = (By.XPATH, '//button[./*[name()="svg" and contains(@class, "lucide-thumbs-down")]]')

# 메시지 편집
ALL_BUBBLES = (By.CSS_SELECTOR, "div[role='article']")
LAST_BUBBLE = (By.CSS_SELECTOR, "div[role='article']:last-child")
EDIT_ICON = (By.CSS_SELECTOR, "button[data-testid='penIcon'], button.edit-message") # EDIT_ICON = (By.CSS_SELECTOR, "[data-testid='penIcon']")
EDIT_TEXTAREA = (By.CSS_SELECTOR, "textarea#edit-chat-input") # EDIT_TEXTAREA = (By.CSS_SELECTOR, "textarea#edit-chat-input")
EDIT_CANCEL_BTN = (By.CSS_SELECTOR, "div.flex.justify-end.gap-4 > button:not(.confirm-edit)") # EDIT_CANCEL_BTN = (By.CSS_SELECTOR, "button.cancel-edit")
EDIT_CONFIRM_BTN = (By.CSS_SELECTOR, "button.confirm-edit")

CHAT_IMAGE_X_BTN = (By.CSS_SELECTOR, "[aria-label*='Close']")
CHAT_DEEP_START_BTN = (By.CLASS_NAME, "bg-primary")
CHAT_USER_MSG = (By.CSS_SELECTOR, "[data-step-type='user_message']")