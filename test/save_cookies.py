from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import json
import time

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://qatrack.elice.io/ai-helpy-chat")
print("🔑 로그인 완료 후 Enter 눌러 쿠키 저장")
input()

cookies = driver.get_cookies()
with open("cookies.json", "w") as f:
    json.dump(cookies, f, indent=4)

print("✅ 쿠키 저장 완료 → cookies.json 생성됨")
driver.quit()
