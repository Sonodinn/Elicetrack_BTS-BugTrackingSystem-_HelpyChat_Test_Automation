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

class TestChat:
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

#TC-079 최근 메시지로 이동하는 테스트
    def test_chat_recent_message(self, driver_browser):
        TIMEOUT = 15
        wait = WebDriverWait(driver_browser, TIMEOUT)

        CHAT_INPUT_LOCATOR = (By.CSS_SELECTOR, 'textarea[placeholder="메시지를 입력하세요..."]')
        LAST_ELEMENT_LOCATOR = (By.XPATH, '(//div[contains(@class, "overflow-y-auto")])[1]/*[last()]')
        FIRST_MESSAGE_LOCATOR = (By.XPATH, '(//div[@data-step-type="user_message"])[1]')
        ARROW_DOWN_BUTTON_LOCATOR = (By.CSS_SELECTOR, 'button:has(svg.lucide-arrow-down)')

        # 1️⃣ 채팅 입력 및 전송
        try:
            chat_input_element = WebDriverWait(driver_browser, 30).until(
                EC.element_to_be_clickable(CHAT_INPUT_LOCATOR)
            )
            chat_input_element.send_keys("명언 20개 알려줘")
            chat_input_element.send_keys(Keys.ENTER)
            print("✅ '명언 20개 알려줘' 입력 후 엔터 키 전송 완료")
        except TimeoutException:
            pytest.fail("❌ 채팅 입력 필드를 30초 내에 찾지 못함")

        # 2️⃣ 챗봇 응답 표시 대기
        try:
            wait.until(EC.visibility_of_element_located(LAST_ELEMENT_LOCATOR))
            print("✅ 챗봇 응답 메시지 표시 확인")
        except Exception:
            pytest.fail("❌ 챗봇 응답 메시지가 표시되지 않음")

        # 3️⃣ 스크롤 테스트
        try:
            first_message_element = wait.until(
                EC.presence_of_element_located(FIRST_MESSAGE_LOCATOR)
            )
            print("✅ 첫 번째 사용자 메시지 요소 존재 확인.")

            # 모든 overflow-y-auto 요소 탐색
            scroll_containers = driver_browser.find_elements(By.CSS_SELECTOR, "div.overflow-y-auto")
            print(f"🧩 overflow-y-auto 요소 개수: {len(scroll_containers)}")

            for i, el in enumerate(scroll_containers):
                scroll_height = driver_browser.execute_script("return arguments[0].scrollHeight;", el)
                client_height = driver_browser.execute_script("return arguments[0].clientHeight;", el)
                scroll_top = driver_browser.execute_script("return arguments[0].scrollTop;", el)
                print(f"➡️  [{i}] scrollHeight={scroll_height}, clientHeight={client_height}, scrollTop={scroll_top}")

            # ✅ 두 번째 요소가 실제 스크롤 가능한 영역
            scroll_container = scroll_containers[1]

            # 렌더 안정화 대기
            time.sleep(1.5)

            # scrollHeight가 clientHeight보다 큰 경우에만 스크롤
            scroll_height = driver_browser.execute_script("return arguments[0].scrollHeight;", scroll_container)
            client_height = driver_browser.execute_script("return arguments[0].clientHeight;", scroll_container)

            if scroll_height > client_height:
                driver_browser.execute_script("""
                    arguments[0].scrollTo({ top: 0, behavior: 'instant' });
                    arguments[0].dispatchEvent(new Event('scroll', { bubbles: true }));
                """, scroll_container)
                time.sleep(0.5)
                scroll_top_value = driver_browser.execute_script("return arguments[0].scrollTop;", scroll_container)
                print(f"🔍 현재 scrollTop 값: {scroll_top_value}")
                assert scroll_top_value == 0 or scroll_top_value < 5, f"❌ 스크롤이 맨 위로 이동하지 않음 (현재 scrollTop={scroll_top_value})"
                print("✅ 실제로 스크롤이 맨 위로 이동했음을 확인")
            else:
                print("⚠️ 현재 스크롤할 영역이 없어 이동 불필요")

        except TimeoutException:
            pytest.fail("❌ 스크롤 테스트 중 요소 탐색 실패 (타임아웃)")
        except AssertionError as ae:
            pytest.fail(str(ae))
        except Exception as e:
            pytest.fail(f"❌ 스크롤 테스트 중 예외 발생: {e}")

        # 4️⃣ 아래 화살표 버튼 클릭 테스트
        try:
            ARROW_DOWN_BUTTON_LOCATOR = (By.XPATH, "//button[.//svg[contains(@class,'lucide-arrow-down')]]")
            arrow_down_button = wait.until(EC.presence_of_element_located(ARROW_DOWN_BUTTON_LOCATOR))

            # JavaScript를 이용해 클릭 (React 이벤트 인식용)
            driver_browser.execute_script("""
                const el = arguments[0];
                el.dispatchEvent(new MouseEvent('click', { bubbles: true }));
            """, arrow_down_button)

            print("✅ '아래 화살표' 버튼 클릭 성공 (JavaScript 강제 클릭)")
        except TimeoutException:
            pytest.fail("❌ '아래 화살표' 버튼을 15초 내에 찾지 못함")
        except Exception as e:
            pytest.fail(f"❌ '아래 화살표' 버튼 클릭 중 예외 발생: {e}")