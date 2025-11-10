import time
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import StaleElementReferenceException

class TestHistoryNewChat:

    def open_new_chat(self, driver_browser):
        """[새 대화] 아이콘 클릭 후 입력창 표시"""
        for _ in range(3):
            try:
                # [새 대화] 메뉴 (아이콘 기준) 클릭
                new_chat_icon = WebDriverWait(driver_browser, 15).until(
                    EC.element_to_be_clickable((By.CSS_SELECTOR, "svg[data-icon='pen-to-square']"))
                )
                driver_browser.execute_script("arguments[0].closest('li,div').click();", new_chat_icon)
                time.sleep(1)

                # 메시지 입력창 로드 대기
                return WebDriverWait(driver_browser, 10).until(
                    EC.presence_of_element_located((By.CSS_SELECTOR, "#message-composer textarea"))
                )
            except StaleElementReferenceException:
                time.sleep(1)
        raise Exception("새 대화 버튼 클릭 실패")

    # TC-054: 채팅 히스토리 – 새 대화 – 세션 생성
    def test_create_chat(self, driver_browser):
        msg = "test 1"
        chat_input = self.open_new_chat(driver_browser)
        ActionChains(driver_browser).click(chat_input).send_keys(msg).send_keys(Keys.ENTER).perform()

        # 메시지 표시 대기
        WebDriverWait(driver_browser, 20).until(
            EC.presence_of_element_located((By.XPATH, f"//div[@role='article' and contains(., '{msg}')]"))
        )

        # 히스토리 목록 반영 확인
        def history_updated(driver_browser):
            try:
                items = driver_browser.find_elements(By.CSS_SELECTOR, "[data-testid='virtuoso-item-list'] a p")
                return any(msg in i.text for i in items if i.text.strip())
            except StaleElementReferenceException:
                return False

        WebDriverWait(driver_browser, 30).until(history_updated)
        assert history_updated(driver_browser), "새 세션이 목록에 표시되지 않음"

    # TC-058: 채팅 히스토리 – 대화 목록 – 기본 정렬
    def test_chat_sort(self, driver_browser):
        msg = "test 2"
        chat_input = self.open_new_chat(driver_browser)

        def get_titles(driver_browser):
            try:
                return [
                    i.text.strip()
                    for i in driver_browser.find_elements(By.CSS_SELECTOR, "[data-testid='virtuoso-item-list'] a p")
                    if i.text.strip()
                ]
            except StaleElementReferenceException:
                return []

        old_titles = get_titles(driver_browser)
        ActionChains(driver_browser).click(chat_input).send_keys(msg).send_keys(Keys.ENTER).perform()

        # 목록 갱신 대기
        def top_is_new(driver_browser):
            titles = get_titles(driver_browser)
            return len(titles) > 0 and titles[0] == msg

        WebDriverWait(driver_browser, 30).until(top_is_new)
        new_titles = get_titles(driver_browser)
        assert new_titles[0] == msg, "새 세션이 목록 최상단에 표시되지 않음"

class TestHistorySearch:

    def open_search(self, driver_browser):
        """[검색] 아이콘 클릭 후 검색창 표시"""
        for _ in range(3):
            try:
                # 사이드바 검색 메뉴 (아이콘 기준) 클릭
                search_icon = WebDriverWait(driver_browser, 10).until(
                    EC.element_to_be_clickable((By.CSS_SELECTOR, "svg[data-icon='magnifying-glass']"))
                )
                driver_browser.execute_script("arguments[0].closest('li,div').click();", search_icon)
                time.sleep(1)

                # 검색창 로드 대기
                return WebDriverWait(driver_browser, 5).until(
                    EC.presence_of_element_located((By.CSS_SELECTOR, "input[placeholder='대화 검색...']"))
                )
            except StaleElementReferenceException:
                time.sleep(1)
        raise Exception("검색창 로드 실패")

    # TC-055: 채팅 히스토리 - 히스토리 검색 - 키워드 검색
    def test_keyword_search(self, driver_browser):
        search_box = self.open_search(driver_browser)
        search_box.send_keys("test")
        time.sleep(2)
        assert driver_browser.find_elements(By.CSS_SELECTOR, "[cmdk-item]"), "검색 결과가 표시되지 않음"
        search_box.send_keys(Keys.ESCAPE)

    # TC-056: 채팅 히스토리 - 히스토리 검색 - 공백 검색
    def test_blank_search(self, driver_browser):
        search_box = self.open_search(driver_browser)
        search_box.send_keys(" ")
        time.sleep(2)
        assert driver_browser.find_elements(By.CSS_SELECTOR, "[cmdk-item]"), "공백 검색 시 전체 목록이 표시되지 않음"
        search_box.send_keys(Keys.ESCAPE)

    # TC-057: 채팅 히스토리 - 히스토리 검색 - 없는 키워드 검색
    def test_no_keyword_search(self, driver_browser):
        search_box = self.open_search(driver_browser)
        search_box.send_keys("zz99")
        time.sleep(2)

        msg = driver_browser.find_element(By.CSS_SELECTOR, "[cmdk-list]").text
        assert "대화 내역이 없습니다" in msg or msg.strip() == "", "'대화 내역이 없습니다' 문구가 표시되지 않음"
        search_box.send_keys(Keys.ESCAPE)

class TestHistoryList:

  def _open_first_menu(self, driver_browser):
    """히스토리 목록의 첫 번째 세션 메뉴 열기 (Stale 방어 포함)"""
    wait = WebDriverWait(driver_browser, 15)

    for _ in range(3):  # 최대 3번 재시도
        try:
            first_item = wait.until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "[data-testid='virtuoso-item-list'] a"))
            )
            first_title = first_item.find_element(By.TAG_NAME, "p").text.strip()
            first_href = first_item.get_attribute("href").strip()

            # 메뉴 버튼 강제 노출
            driver_browser.execute_script("""
                const btn = arguments[0].querySelector('.menu-button button');
                if (btn) {
                    btn.style.opacity = '1';
                    btn.style.visibility = 'visible';
                    btn.style.pointerEvents = 'auto';
                }
            """, first_item)
            time.sleep(1)

            # 메뉴 버튼 클릭
            menu_button = first_item.find_element(By.CSS_SELECTOR, ".menu-button button")
            driver_browser.execute_script("arguments[0].click();", menu_button)
            time.sleep(1)
            return first_title, first_href

        except StaleElementReferenceException:
            print("[WARN] Stale element detected — retrying _open_first_menu()")
            time.sleep(1)
            continue

    raise Exception("첫 번째 메뉴 열기 실패 — stale element 재시도 초과")

  # TC-059: 채팅 히스토리 - 대화 목록 - 세션 삭제
  def test_delete_chat(self, driver_browser):
      wait = WebDriverWait(driver_browser, 15)
      title, href = self._open_first_menu(driver_browser)

      # 아이콘 기반으로 [삭제] 메뉴 클릭
      delete_icon = wait.until(
          EC.element_to_be_clickable((By.CSS_SELECTOR, "svg[data-icon='trash']"))
      )
      driver_browser.execute_script("arguments[0].closest('li').click();", delete_icon)

      # 다이얼로그 내 [삭제] 버튼 클릭 (빨간색 버튼 기준)
      confirm_delete = wait.until(
          EC.element_to_be_clickable((By.CSS_SELECTOR, ".MuiDialogActions-root button.MuiButton-containedError"))
      )
      confirm_delete.click()

      # 삭제 성공 여부 확인
      def chat_deleted(driver_browser):
          try:
              hrefs = [
                  i.get_attribute("href").strip()
                  for i in driver_browser.find_elements(By.CSS_SELECTOR, "[data-testid='virtuoso-item-list'] a")
              ]
              return href not in hrefs
          except Exception:
              return False
          
  # TC-060: 채팅 히스토리 - 대화 목록 - 세션 삭제 취소
  def test_cancel_delete_chat(self, driver_browser):
      """[삭제] 클릭 후 '취소'를 눌렀을 때 세션이 유지되는지 확인"""
      wait = WebDriverWait(driver_browser, 15)
      title, href = self._open_first_menu(driver_browser)

      # [삭제] 메뉴 아이콘 클릭
      delete_icon = wait.until(
          EC.element_to_be_clickable((By.CSS_SELECTOR, "svg[data-icon='trash']"))
      )
      driver_browser.execute_script("arguments[0].closest('li').click();", delete_icon)

      # 다이얼로그의 [취소] 버튼 클릭
      cancel_button = wait.until(
          EC.element_to_be_clickable(
              (By.CSS_SELECTOR, ".MuiDialogActions-root button.MuiButton-containedInherit")
          )
      )
      cancel_button.click()
      time.sleep(1)

      # 다이얼로그 닫힘 확인
      wait.until(EC.invisibility_of_element_located(
          (By.CSS_SELECTOR, ".MuiDialogActions-root")
      ))

      # 세션이 여전히 목록에 남아 있는지 확인
      def session_still_exists(driver):
          try:
              hrefs = [
                  i.get_attribute("href").strip()
                  for i in driver.find_elements(By.CSS_SELECTOR, "[data-testid='virtuoso-item-list'] a")
              ]
              return href in hrefs
          except StaleElementReferenceException:
              return False

      WebDriverWait(driver_browser, 15).until(session_still_exists)
      assert session_still_exists(driver_browser), f"'{title}' 세션이 잘못 삭제됨({href})"
      print(f"'{title}' 세션 삭제 취소됨 — 목록에 그대로 유지 확인 완료")

  # TC-061: 채팅 히스토리 - 대화 목록 - 세션 이름 변경
  def test_rename_chat(self, driver_browser):
      wait = WebDriverWait(driver_browser, 15)
      title, href = self._open_first_menu(driver_browser)

      # 아이콘 기반으로 [이름 변경] 클릭
      rename_icon = wait.until(
          EC.element_to_be_clickable((By.CSS_SELECTOR, "svg[data-icon='pen']"))
      )
      driver_browser.execute_script("arguments[0].closest('li').click();", rename_icon)

      # 입력창 대기
      input_box = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='text']")))

      # 이름 변경
      new_name = f"{title}_renamed"

      # 기존 텍스트 완전 삭제 (React/Vue 대응)
      input_box.send_keys(Keys.CONTROL, "a")
      input_box.send_keys(Keys.BACKSPACE)

      # 새 이름 입력 및 제출
      input_box.send_keys(new_name)
      time.sleep(1)
      input_box.submit()

      # 변경 반영 확인
      def renamed(driver_browser):
          try:
              titles = [
                  i.text.strip()
                  for i in driver_browser.find_elements(
                      By.CSS_SELECTOR, "[data-testid='virtuoso-item-list'] a p"
                  )
                  if i.text.strip()
              ]
              return new_name in titles
          except Exception:
              return False

      WebDriverWait(driver_browser, 15).until(renamed)
      print(f"'{title}' → '{new_name}' 세션 이름 변경됨")

  # TC-062: 채팅 히스토리 - 대화 목록 - 세션 이름 변경 취소
  def test_cancel_rename_chat(self, driver_browser):
      wait = WebDriverWait(driver_browser, 15)
      title, href = self._open_first_menu(driver_browser)

      # 아이콘 기반으로 [이름 변경] 메뉴 클릭
      rename_icon = wait.until(
          EC.element_to_be_clickable((By.CSS_SELECTOR, "svg[data-icon='pen']"))
      )
      driver_browser.execute_script("arguments[0].closest('li').click();", rename_icon)

      # 입력창 대기
      input_box = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='text']")))
      input_box.send_keys(Keys.CONTROL, "a")
      input_box.send_keys(Keys.BACKSPACE)
      input_box.send_keys(f"{title}_cancel")

      # 다이얼로그 내 [취소] 버튼 클릭
      cancel_button = wait.until(
          EC.element_to_be_clickable((
              By.CSS_SELECTOR,
              ".MuiDialogActions-root button.MuiButton-containedInherit"
          ))
      )
      cancel_button.click()

      # 팝업 닫힘 확인
      time.sleep(1)
      dialogs = driver_browser.find_elements(By.CSS_SELECTOR, ".MuiDialogActions-root")
      assert not dialogs, "이름 변경 취소 후 팝업이 닫히지 않음"

      # 세션 이름이 변경되지 않아야 함
      titles = [
          i.text.strip()
          for i in driver_browser.find_elements(
              By.CSS_SELECTOR, "[data-testid='virtuoso-item-list'] a p"
          )
          if i.text.strip()
      ]
      assert title in titles, f"'{title}' 세션 이름이 잘못 변경됨 (취소 동작 실패)"
      print(f"'{title}' 세션 이름 변경 취소됨")

