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

#TC-072 : 기본 채팅 복사 기능 테스트

class TestchatCopy:
    def test_chat_copy(self,driver_browser):
        CHAT_INPUT_LOCATOR = (By.CSS_SELECTOR, 'textarea[placeholder="메시지를 입력하세요..."]')
        LAST_ELEMENT_LOCATOR = (By.XPATH, '(//div[contains(@class, "overflow-y-auto")])[1]/*[last()]')
        CHAT_COPY_LOCATOR = (By.XPATH, '//button[./*[name()="svg" and contains(@class, "lucide-copy")]]')
        
        TIMEOUT = 15
        wait = WebDriverWait(driver_browser, TIMEOUT)

        try:
            chat_input_element = wait.until(
                EC.element_to_be_clickable(CHAT_INPUT_LOCATOR))
            
            chat_input_element.send_keys("안녕 엘리스")
            chat_input_element.send_keys(Keys.ENTER)
            print("✅ '안녕 엘리스' 입력 후 엔터 키 전송 완료")      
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
    def test_chat_return_dislike_feedback(self, driver_browser):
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