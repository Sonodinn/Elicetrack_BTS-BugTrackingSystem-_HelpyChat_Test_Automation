# tests/test_chat_edit.py
import time
import pytest
from src.pages.chat_page import ChatPage
from selenium.webdriver.common.keys import Keys

class TestMessageEdit:

    # TC-069 : 메시지 수정 모드 진입
    def test_edit_mode_display(self, driver_browser):
        chat = ChatPage(driver_browser)

        chat.open_first_session()
        chat.open_edit_mode()

        assert chat.is_edit_mode(), "❌ 편집 영역이 표시되지 않음"

    # TC-070 : 수정 취소
    def test_edit_cancel(self, driver_browser):
        chat = ChatPage(driver_browser)

        chat.open_first_session()
        old_text = chat.get_last_message()

        chat.open_edit_mode()
        chat.input_edit_text(" (수정 중)")
        chat.cancel_edit()

        assert chat.get_last_message() == old_text, "❌ 취소 후 메시지가 변경됨"

    # TC-071 : 수정 완료
    def test_edit_confirm(self, driver_browser):
        chat = ChatPage(driver_browser)

        chat.open_first_session()
        old = chat.get_last_message()
        new_text = f"{old}_edited"

        chat.open_edit_mode()
        chat.set_edit_text(new_text)
        chat.confirm_edit()

        assert chat.last_message_contains(new_text), "❌ 수정된 메시지가 표시되지 않음"
