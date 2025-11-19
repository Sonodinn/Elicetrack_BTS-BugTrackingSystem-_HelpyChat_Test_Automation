# tests/test_chat.py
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
from src.pages.chat_plus_page import ChatPlusPage
from src.pages.chat_page import ChatPage
from src.utils import locator

class TestMessageEdit:

    # TC-069 : 메시지 수정 모드 진입
    def test_edit_mode_display(self, driver_browser):
        chat = ChatPage(driver_browser)

        chat.open_first_session()
        chat.open_edit_mode()

        assert chat.is_edit_mode(), "❌ 테스트 실패: 편집 textarea가 표시되지 않음"

    # TC-070 : 메시지 수정 취소
    def test_edit_cancel(self, driver_browser):
        chat = ChatPage(driver_browser)

        chat.open_first_session()
        old_text = chat.get_last_message()

        chat.open_edit_mode()
        chat.input_edit_text(" (수정 중)")
        chat.cancel_edit()

        assert chat.get_last_message() == old_text, "❌ 테스트 실패: 취소 후 메시지가 원래대로 복원되지 않음"

    # TC-071 : 메시지 수정 완료
    def test_edit_confirm(self, driver_browser):
        chat = ChatPage(driver_browser)

        chat.open_first_session()
        before = chat.get_last_message()
        new_text = f"{before}_edited"

        chat.open_edit_mode()
        chat.set_edit_text(new_text)
        chat.confirm_edit()

        assert chat.last_message_contains(new_text), "❌ 테스트 실패: 수정된 메시지가 반영되지 않음"

#TC-072 : 기본 채팅 복사 기능 테스트
class TestChat:
    def test_chat_copy(self, chat_plus_page, driver_browser):

        try:            
            chat_plus_page.chatplus_send_message("안녕 엘리스")
            print("✅ '안녕 엘리스' 입력 전송 완료")      
        except TimeoutException:
            assert False, ("❌ 채팅 입력 필드를 찾지 못함")

        try:
            chat_plus_page.wait_visibility_element(locator.LAST_ELEMENT_LOCATOR)
            print("✅ 챗봇 응답 메시지 화면 표시 확인")
        except Exception:
            assert False, ("❌ 챗봇 응답 메시지가 표시되지 않음")

        try:
            chat_copy_element = chat_plus_page.wait_clickable(locator.CHAT_COPY_LOCATOR)
            chat_copy_element.click()
            print("✅ 복사하기 버튼 클릭 성공")
            
        except Exception:
            assert False, ("❌ 복사 버튼이 클릭 가능하지 않음")

        time.sleep(2)

#TC-073 기본 채팅 좋아요 피드백 버튼 테스트
    def test_chat_like_feedback(self, chat_plus_page, driver_browser):
        try:
            chat_like_element = chat_plus_page.wait_visibility_element(locator.LIKE_BUTTON_LOCATOR)
            chat_like_element.click()
            print("✅ 좋아요 버튼 클릭 완료")
        except Exception:
            assert False, ("❌ 테스트 실패: 좋아요 버튼을 찾을 수 없음")

        time.sleep(2)

        try:
            x_button_element = chat_plus_page.wait_visibility_element(locator.CLOSE_BUTTON_LOCATOR)
            x_button_element.click()
            print("✅ 닫기 버튼 클릭 완료")
        except Exception:
            assert False, ("❌ 테스트 실패: 닫기 버튼을 찾을 수 없음")

#TC-074 기본 채팅 좋아요 피드백 제출 테스트
    def test_chat_push_like_feedback(self, chat_plus_page, driver_browser):    
         
        time.sleep(2)

        try:
            chat_like_element = chat_plus_page.wait_clickable(locator.LIKE_BUTTON_LOCATOR)
            chat_like_element.click()
            print("✅ 좋아요 버튼 클릭 완료")
        except Exception:
            assert False, ("❌ 테스트 실패: 좋아요 버튼을 찾을 수 없음")

        try:
            push_element = chat_plus_page.wait_clickable(locator.PUSH_BUTTON_LOCATOR)
            push_element.click()
            print("✅ 피드백 제출 버튼 클릭 완료")
        except Exception:
            assert False, ("❌ 테스트 실패: 피드백 버튼을 찾을 수 없음")
            
        try:
            chat_plus_page.wait_visibility_element(locator.TOAST_SUCCESS_LOCATOR)
            print("✅ Assertion 성공: 피드백 성공 토스트 알림 표시 확인")

        except TimeoutException:
            pytest.fail("❌ Assertion 실패: '피드백이 업데이트되었습니다' 알림이 나타나지 않음")
        except NoSuchElementException:
            pytest.fail("❌ Assertion 실패: 토스트 알림 로케이터가 잘못되었습니다.")

#TC-075 기본 채팅 좋아요 피드백 되돌리기 테스트
    def test_chat_return_like_feedback(self, chat_plus_page, driver_browser):
        
        time.sleep(2)

        try:
            chat_like_element = chat_plus_page.wait_clickable(locator.LIKE_BUTTON_LOCATOR)
            chat_like_element.click()
            print("✅ 좋아요 버튼 클릭 완료")
        except Exception:
            assert False, ("❌ 테스트 실패: 좋아요 버튼을 찾을 수 없음")

#TC-076 기본 채팅 싫어요 피드백 버튼 테스트
    def test_chat_dislike_feedback(self, chat_plus_page, driver_browser):
        
        time.sleep(2)

        try:
            chat_dislike_element = chat_plus_page.wait_clickable(locator.DISLIKE_BUTTON_LOCATOR)
            chat_dislike_element.click()
            print("✅ 싫어요 버튼 클릭 완료")
        except Exception:
            assert False, ("❌ 테스트 실패: 싫어요 버튼을 찾을 수 없음")

        time.sleep(2)

        try:
            x_button_element = chat_plus_page.wait_clickable(locator.CLOSE_BUTTON_LOCATOR)
            x_button_element.click()
            print("✅ 닫기 버튼 클릭 완료")
        except Exception:
            assert False, ("❌ 테스트 실패: 닫기 버튼을 찾을 수 없음")

#TC-077 기본 채팅 싫어요 피드백 제출 테스트
    def test_chat_push_dislike_feedback(self, chat_plus_page, driver_browser):

        time.sleep(2)

        try:
            chat_dislike_element = chat_plus_page.wait_clickable(locator.DISLIKE_BUTTON_LOCATOR)
            chat_dislike_element.click()
            print("✅ 싫어요 버튼 클릭 완료")
        except Exception:
            assert False, ("❌ 테스트 실패: 싫어요 버튼을 찾을 수 없음")
        
        try:
            push_element = chat_plus_page.wait_clickable(locator.PUSH_BUTTON_LOCATOR)
            push_element.click()
            print("✅ 피드백 제출 버튼 클릭 완료")
        except Exception:
            assert False, ("❌ 테스트 실패: 피드백 버튼을 찾을 수 없음")

        try:
            chat_plus_page.wait_visibility_element(locator.TOAST_SUCCESS_LOCATOR)
            print("✅ Assertion 성공: 피드백 성공 토스트 알림 표시 확인")

        except TimeoutException:
            pytest.fail("❌ Assertion 실패: '피드백이 업데이트되었습니다' 알림이 나타나지 않음")
        except NoSuchElementException:
            pytest.fail("❌ Assertion 실패: 토스트 알림 로케이터가 잘못되었습니다.")

#TC-078 기본 채팅 싫어요 피드백 되돌리기 테스트
    def test_chat_return_dislike_feedback(self, chat_plus_page, driver_browser):

        time.sleep(2)
        
        try:
            chat_dislike_element = chat_plus_page.wait_clickable(locator.DISLIKE_BUTTON_LOCATOR)
            chat_dislike_element.click()
            print("✅ 싫어요 버튼 클릭 완료")
        except Exception:
            assert False, ("❌ 테스트 실패: 싫어요 버튼을 찾을 수 없음")

#TC-079 최근 메시지로 이동하는 테스트
    def test_chat_scroll_and_arrow(self, chat_plus_page, driver_browser):
        chat_plus_page.new_chat_btn_click()

        try:
            chat_plus_page.chatplus_send_message("명언 11개 알려줘")
            print("✅ 메시지 입력 및 전송 완료")
        except TimeoutException:
            pytest.fail("❌ 채팅 입력 필드를 찾지 못함")

        try:
            chat_plus_page.wait_clickable(locator.CHAT_COPY_LOCATOR)
            print("✅ 챗봇 응답 완료: 복사 버튼 활성화 확인")
        except TimeoutException:
            pytest.fail("❌ 챗봇 응답 메시지가 표시되지 않거나 복사 버튼이 활성화되지 않음")

        try:
            scroll_containers = driver_browser.find_elements(By.CSS_SELECTOR, "div.overflow-y-auto")
            if len(scroll_containers) < 2:
                pytest.fail("❌ 메시지 스크롤 영역을 찾지 못함")

            message_scroll_container = scroll_containers[1]

            driver_browser.execute_script("""
                const el = arguments[0];
                el.scrollTo({ top: 0, behavior: 'instant' });
                el.dispatchEvent(new Event('scroll', { bubbles: true }));
            """, message_scroll_container)
            time.sleep(0.3)  

            scroll_top_value = driver_browser.execute_script("return arguments[0].scrollTop;", message_scroll_container)
            assert scroll_top_value == 0, f"❌ 스크롤이 맨 위로 이동하지 않음 (scrollTop={scroll_top_value})"
            print("✅ 실제 메시지 영역 스크롤 맨 위 이동 완료")
        except Exception as e:
            pytest.fail(f"❌ 메시지 스크롤 테스트 중 예외 발생: {e}")

        try:
            arrow_down_button = chat_plus_page.wait_clickable(
                (By.CSS_SELECTOR, "div.absolute.bottom-4 button.rounded-full svg.lucide-arrow-down")
            )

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