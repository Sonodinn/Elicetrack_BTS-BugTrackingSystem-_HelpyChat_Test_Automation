# QA 자동화 프로젝트

Python·Selenium 기반 웹 어플리케이션 UI 테스트 자동화 프로젝트

---

## 📌 프로젝트 개요

이 프로젝트는 **Python + Selenium + pytest** 기반으로 웹 서비스의 핵심 기능을 자동화 테스트하는 실습형 QA 프로젝트입니다.
테스터의 반복 업무를 코드화하여 **테스트 신뢰도 향상**, **회귀 테스트 속도 단축**, **안정적 품질 검증**을 목표로 합니다.

---

## 🎯 프로젝트 목표

* 웹 UI 자동화 테스트 설계·구현 능력 향상
* POM(Page Object Model) 구조 기반의 유지보수성 높은 테스트 코드 작성
* pytest + Selenium 사용 경험 축적
* GitLab 기반 협업 및 CI 환경 경험

---

## 🛠 기술 스택

* **Python**: 3.x
* **Selenium WebDriver**
* **pytest**
* **Chromedriver 자동 설치(ChromeDriverManager)**
* **GitLab**: 이슈·MR·브랜치 전략 기반 협업

---

## ⚙️ 테스트 범위

### 1. 계정 & 빌링

* 로그인 / 로그아웃
* 세션 유지 여부
* 계정 진입 후 UI 정상 로드

### 2. 채팅 히스토리

* 새 채팅 생성
* 히스토리 검색
* 세션 타이틀 수정/삭제
* 세션 리스트 로딩 및 필터링

### 3. 채팅 기본 기능

* AI 메시지 송수신
* 메시지 복사
* 응답 메시지 평가(좋아요/싫어요)
* 메시지 수정
* 최신 메시지 자동 스크롤

### 4. 고급 기능

* 파일 업로드
* 심층 조사
* 구글 검색
* PPT 자동 생성
* 퀴즈 생성
* 이미지 생성

### 5. 맞춤형 기능

* 에이전트 생성
* 에이전트 조회
* 에이전트 수정/삭제
* 권한 및 공개 범위 검증

---

## 🚀 시작하기

### 1. 필수 요구사항

* Python 3.x
* Chrome 브라우저
* ChromeDriverManager 사용 시 별도 드라이버 설치 불필요

### 2. 설치

```bash
git clone <repository-url>
cd project
pip install -r requirements.txt
```

### 3. 테스트 실행

```bash
pytest -v
```

특정 테스트만 실행

```bash
pytest tests/test_history.py::TestHistory::test_search
```

---

## 📁 프로젝트 구조

```plaintext
bts_team1/
├── README.md
├── requirements.txt
├── Dockerfile
├── Jenkinsfile
├── pytest.ini
├── conftest.py
│
├── reports/
│   ├── logs/
│   │   ├── test_result.log
│   │   └── logfolder.txt
│   └── screenshots/
│       └── screenshotsfolder.txt
│
├── src/
│   ├── config/
│   │   ├── config.json
│   │   └── configfolder.txt
│   │
│   ├── pages/                     # Page Object Model
│   │   ├── base_page.py
│   │   ├── login_page.py
│   │   ├── account_page.py
│   │   ├── main_page.py
│   │   ├── chat_page.py
│   │   ├── chat_plus_page.py
│   │   ├── agent_page.py
│   │   └── history_page.py
│   │
│   ├── resource/                  # 테스트용 파일
│   │   ├── test_upload_file.txt
│   │   ├── test_zip.zip
│   │   └── resourcefolder.txt
│   │
│   └── utils/                     # 공통 도구 / 로케이터
│       ├── locator.py
│       ├── utilsfolder.txt
│       └── __init__.py
│
└── tests/
    ├── test_account_login.py
    ├── test_agent.py
    ├── test_chat.py
    ├── test_chat_plus.py
    ├── test_history.py
    └── __init__.py

```

---

## 📌 주요 구현 특징

### ✔ Page Object Model(POM) 적용

중복 없는 구조, 유지보수 편리, 테스트·페이지 로직 분리.

### ✔ BasePage 공통화

* Element 탐색/클릭/스크롤
* Mac/Windows 키 입력 통합 처리
* 명시적 대기(Explicit Wait) 일원화

### ✔ 안정성 강화

* StaleElement 처리 로직
* TimeoutException 대비 안전 탐색
* 스크롤 테스트 안정화

### ✔ 로깅 & 테스트 독립성

* 로그 자동 저장
* 테스트 간 상태 간섭 최소화 디자인

---

## 📈 테스트 결과 예시

스크린샷 / Jenkins 콘솔 결과 / pytest summary

---

## 💬 팀 협업 방식

* GitLab MR 기반 코드 리뷰
* 매일 Scrum·Stand-up
* 로케이터·POM 구조 통일
* Jenkins 연동 기본 구축 예정

---

## ✨ 회고

* 베이스·POM 정비에 시간이 들었지만 전체 코드 품질이 크게 향상됨
* Windows/Mac 크로스 플랫폼 대응 성공
* 명시적 대기·로케이터 일관성 확보 → 테스트 안정도 증가
* 다음 목표: API 연계 테스트, CI/CD 자동 실행 강화

---

## 📎 참고자료

* Selenium Official Docs
* pytest Docs
* GitLab Flow

---
