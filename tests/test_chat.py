import pytest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import StaleElementReferenceException, TimeoutException, NoSuchElementException
from selenium.webdriver.common.keys import Keys
from src.pages.login_page import LoginPage
from src.pages.main_page import MainPage
from src.pages.chat_plus_page import ChatPage
from src.utils import locator

#TC-072 : 기본 채팅 복사 기능 테스트

class TestChat:
    def test_chat_copy(self,chat_page, driver_browser):
        LAST_ELEMENT_LOCATOR = (By.XPATH, '(//div[contains(@class, "overflow-y-auto")])[1]/*[last()]')
        CHAT_COPY_LOCATOR = (By.XPATH, '//button[./*[name()="svg" and contains(@class, "lucide-copy")]]')
        
        TIMEOUT = 15
        wait = WebDriverWait(driver_browser, TIMEOUT)

        try:            
            chat_page.chatplus_send_message("안녕 엘리스")
            print("✅ '안녕 엘리스' 입력 전송 완료")      
        except TimeoutException:
            assert False, ("❌ 채팅 입력 필드를 찾지 못함")

        try:
            wait.until(EC.visibility_of_element_located(LAST_ELEMENT_LOCATOR))
            print("✅ 챗봇 응답 메시지 화면 표시 확인")
        except Exception:
            assert False, ("❌ 챗봇 응답 메시지가 표시되지 않음")

        try:
            chat_copy_element = wait.until(
                EC.element_to_be_clickable(CHAT_COPY_LOCATOR))
            chat_copy_element.click()
            print("✅ 복사하기 버튼 클릭 성공")
            
        except Exception:
            assert False, ("❌ 복사 버튼이 클릭 가능하지 않음")
        
        time.sleep(2)

#TC-073 기본 채팅 좋아요 피드백 버튼 테스트
    def test_chat_like_feedback(self, driver_browser):
        
        LIKE_BUTTON_LOCATOR = (By.XPATH, '//button[./*[name()="svg" and contains(@class, "lucide-thumbs-up")]]')
        CLOSE_BUTTON_LOCATOR = (By.XPATH, '//button[./*[name()="svg" and contains(@class, "lucide-x")]]')

        TIMEOUT = 15
        wait = WebDriverWait(driver_browser, TIMEOUT)

        try:
            chat_like_element = wait.until(
                EC.element_to_be_clickable(LIKE_BUTTON_LOCATOR))
            chat_like_element.click()
            print("✅ 좋아요 버튼 클릭 완료")
        except Exception:
            assert False, ("❌ 테스트 실패: 좋아요 버튼을 찾을 수 없음")

        time.sleep(2)

        try:
            x_button_element = wait.until(
                EC.element_to_be_clickable(CLOSE_BUTTON_LOCATOR))
            x_button_element.click()
            print("✅ 닫기 버튼 클릭 완료")
        except Exception:
            assert False, ("❌ 테스트 실패: 닫기 버튼을 찾을 수 없음")

#TC-074 기본 채팅 좋아요 피드백 제출 테스트
    def test_chat_push_like_feedback(self, driver_browser):
        LIKE_BUTTON_LOCATOR = (By.XPATH, '//button[./*[name()="svg" and contains(@class, "lucide-thumbs-up")]]') 
        PUSH_BUTTON_LOCATOR = (By.XPATH, "//button[@id='submit-feedback']")
        TOAST_SUCCESS_LOCATOR = (By.XPATH, "//li[div/div[text()='피드백이 업데이트되었습니다']]")  
        TIMEOUT = 15
        wait = WebDriverWait(driver_browser, TIMEOUT)

        time.sleep(2)
        
        try:
            chat_like_element = wait.until(
                EC.element_to_be_clickable(LIKE_BUTTON_LOCATOR))
            chat_like_element.click()
            print("✅ 좋아요 버튼 클릭 완료")
        except Exception:
            assert False, ("❌ 테스트 실패: 좋아요 버튼을 찾을 수 없음")

        try:
            push_element = wait.until(
                EC. element_to_be_clickable(PUSH_BUTTON_LOCATOR))
            push_element.click()
            print("✅ 피드백 제출 버튼 클릭 완료")
        except Exception:
            assert False, ("❌ 테스트 실패: 피드백 버튼을 찾을 수 없음")

        try:
            wait.until(EC.visibility_of_element_located(TOAST_SUCCESS_LOCATOR))
            print("✅ Assertion 성공: 피드백 성공 토스트 알림 표시 확인")

        except TimeoutException:
            pytest.fail("❌ Assertion 실패: '피드백이 업데이트되었습니다' 알림이 나타나지 않음")
        except NoSuchElementException:
            pytest.fail("❌ Assertion 실패: 토스트 알림 로케이터가 잘못되었습니다.")

#TC-075 기본 채팅 좋아요 피드백 되돌리기 테스트
    def test_chat_return_like_feedback(self, driver_browser):
        LIKE_BUTTON_LOCATOR = (By.XPATH, '//button[./*[name()="svg" and contains(@class, "lucide-thumbs-up")]]')
        TIMEOUT = 15
        wait = WebDriverWait(driver_browser, TIMEOUT)

        time.sleep(2)
        try:
            chat_like_element = wait.until(
                EC.element_to_be_clickable(LIKE_BUTTON_LOCATOR))
            chat_like_element.click()
            print("✅ 좋아요 버튼 클릭 완료")
        except Exception:
            assert False, ("❌ 테스트 실패: 좋아요 버튼을 찾을 수 없음")

#TC-076 기본 채팅 싫어요 피드백 버튼 테스트
    def test_chat_dislike_feedback(self, driver_browser):
        DISLIKE_BUTTON_LOCATOR = (By.XPATH, '//button[./*[name()="svg" and contains(@class, "lucide-thumbs-down")]]')
        CLOSE_BUTTON_LOCATOR = (By.XPATH, '//button[./*[name()="svg" and contains(@class, "lucide-x")]]')        
        TIMEOUT = 15        
        wait = WebDriverWait(driver_browser, TIMEOUT)

        time.sleep(2)

        try:
            chat_dislike_element = wait.until(
                EC.element_to_be_clickable(DISLIKE_BUTTON_LOCATOR))
            chat_dislike_element.click()
            print("✅ 싫어요 버튼 클릭 완료")
        except Exception:
            assert False, ("❌ 테스트 실패: 싫어요 버튼을 찾을 수 없음")
        
        time.sleep(2)

        try:
            x_button_element = wait.until(
                EC.element_to_be_clickable(CLOSE_BUTTON_LOCATOR))
            x_button_element.click()
            print("✅ 닫기 버튼 클릭 완료")
        except Exception:
            assert False, ("❌ 테스트 실패: 닫기 버튼을 찾을 수 없음")

#TC-077 기본 채팅 싫어요 피드백 제출 테스트
    def test_chat_push_dislike_feedback(self, driver_browser):
        DISLIKE_BUTTON_LOCATOR = (By.XPATH, '//button[./*[name()="svg" and contains(@class, "lucide-thumbs-down")]]')
        PUSH_BUTTON_LOCATOR = (By.XPATH, "//button[@id='submit-feedback']")
        TOAST_SUCCESS_LOCATOR = (By.XPATH, "//li[div/div[text()='피드백이 업데이트되었습니다']]")    
        TIMEOUT = 15
        wait = WebDriverWait(driver_browser, TIMEOUT)

        time.sleep(2)

        try:
            chat_dislike_element = wait.until(
                EC.element_to_be_clickable(DISLIKE_BUTTON_LOCATOR))
            chat_dislike_element.click()
            print("✅ 싫어요 버튼 클릭 완료")
        except Exception:
            assert False, ("❌ 테스트 실패: 싫어요 버튼을 찾을 수 없음")
        
        try:
            push_element = wait.until(
                EC. element_to_be_clickable(PUSH_BUTTON_LOCATOR))
            push_element.click()
            print("✅ 피드백 제출 버튼 클릭 완료")
        except Exception:
            assert False, ("❌ 테스트 실패: 피드백 버튼을 찾을 수 없음")

        try:
            wait.until(EC.visibility_of_element_located(TOAST_SUCCESS_LOCATOR))
            print("✅ Assertion 성공: 피드백 성공 토스트 알림 표시 확인")

        except TimeoutException:
            pytest.fail("❌ Assertion 실패: '피드백이 업데이트되었습니다' 알림이 나타나지 않음")
        except NoSuchElementException:
            pytest.fail("❌ Assertion 실패: 토스트 알림 로케이터가 잘못되었습니다.")

#TC-078 기본 채팅 싫어요 피드백 되돌리기 테스트
    def test_chat_return_dislike_feedback(self, chat_page, driver_browser):
        DISLIKE_BUTTON_LOCATOR = (By.XPATH, '//button[./*[name()="svg" and contains(@class, "lucide-thumbs-down")]]')
        TIMEOUT = 15
        wait = WebDriverWait(driver_browser, TIMEOUT)

        time.sleep(2)

        try:
            chat_dislike_element = wait.until(
                EC.element_to_be_clickable(DISLIKE_BUTTON_LOCATOR))
            chat_dislike_element.click()
            print("✅ 싫어요 버튼 클릭 완료")
        except Exception:
            assert False, ("❌ 테스트 실패: 싫어요 버튼을 찾을 수 없음")

        chat_page.new_chat_btn_click()

#TC-079 최근 메시지로 이동하는 테스트
    def test_chat_scroll_and_arrow(self, chat_page, driver_browser):
        TIMEOUT = 15
        wait = WebDriverWait(driver_browser, TIMEOUT)

        # 📌 LOCATORS
        LAST_ELEMENT_LOCATOR = (By.XPATH, '(//div[contains(@class, "overflow-y-auto")])[1]/*[last()]')
        FIRST_MESSAGE_LOCATOR = (By.XPATH, '(//div[@data-step-type="user_message"])[1]')
        CHAT_COPY_LOCATOR = (By.XPATH, '//button[./*[name()="svg" and contains(@class, "lucide-copy")]]')

        # 1️⃣ 채팅 입력 및 전송
        try:
            chat_page.chatplus_send_message("명언 11개 알려줘")
            print("✅ 메시지 입력 및 전송 완료")
        except TimeoutException:
            pytest.fail("❌ 채팅 입력 필드를 찾지 못함")

        # 2️⃣ 챗봇 응답 대기
        try:
            wait.until(EC.element_to_be_clickable(CHAT_COPY_LOCATOR))
            print("✅ 챗봇 응답 완료: 복사 버튼 활성화 확인")
        except TimeoutException:
            pytest.fail("❌ 챗봇 응답 메시지가 표시되지 않거나 복사 버튼이 활성화되지 않음")

        # 3️⃣ 실제 메시지 영역만 스크롤 맨 위로 이동
        try:
            scroll_containers = driver_browser.find_elements(By.CSS_SELECTOR, "div.overflow-y-auto")
            if len(scroll_containers) < 2:
                pytest.fail("❌ 메시지 스크롤 영역을 찾지 못함")

            # 실제 메시지 컨테이너 (두 번째 overflow-y-auto)
            message_scroll_container = scroll_containers[1]

            # 맨 위로 스크롤
            driver_browser.execute_script("""
                const el = arguments[0];
                el.scrollTo({ top: 0, behavior: 'instant' });
                el.dispatchEvent(new Event('scroll', { bubbles: true }));
            """, message_scroll_container)
            time.sleep(0.5)  # 안정화

            scroll_top_value = driver_browser.execute_script("return arguments[0].scrollTop;", message_scroll_container)
            assert scroll_top_value == 0, f"❌ 스크롤이 맨 위로 이동하지 않음 (scrollTop={scroll_top_value})"
            print("✅ 실제 메시지 영역 스크롤 맨 위 이동 완료")
        except Exception as e:
            pytest.fail(f"❌ 메시지 스크롤 테스트 중 예외 발생: {e}")

        # 4️⃣ 아래 화살표 버튼 클릭
        try:
            # 버튼이 화면에 나타날 때까지 대기
            arrow_down_button = wait.until(
                EC.element_to_be_clickable(
                    (By.CSS_SELECTOR, "div.absolute.bottom-4 button.rounded-full svg.lucide-arrow-down")
                )
            )

            # svg가 아닌 버튼 element 자체를 클릭해야 제대로 동작
            arrow_down_button_parent = arrow_down_button.find_element(By.XPATH, "..")

            driver_browser.execute_script("""
                const el = arguments[0];
                el.scrollIntoView({behavior: 'smooth', block: 'center'});
                el.click();
            """, arrow_down_button_parent)

            print("✅ 아래 화살표 버튼 클릭 성공")
        except TimeoutException:
            pytest.fail("❌ 아래 화살표 버튼을 찾지 못함")
        except Exception as e:
            pytest.fail(f"❌ 아래 화살표 버튼 클릭 중 예외 발생: {e}")