# 🐞🔎 BTS(Bug Tracking System)
Python + Selenium 기반으로
웹 서비스의 품질 향상을 위해 E2E 테스트 자동화를 수행하는 프로젝트입니다.

본 프로젝트는 Elice AI Helpy Chat의 기능 안정성 검증 및
테스트 자동화 역량 향상을 목표로 합니다.

## 📚 프로젝트 목표
- Python 기반 UI 테스트 자동화 템플릿 구축  
- Selenium을 활용한 웹 UI 테스트 작성
- pytest 기반 테스트 구조 및 실행 체계 확립
- 반복되는 QA 작업 자동화를 통한 테스트 생산성 향상
- 버그 트래킹 시스템 경험 축적 및 품질 프로세스 강화

## 🎥 시연 영상
[<img src="./src/resource/thumbnail_bts.png" width="350px" height="220px">](https://www.youtube.com/watch?v=haptnjck4jc)

## 🛠️ 기술 스택 
| 항목 | 기술 |  
|:---:|---|
|언어|![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)|
|테스트 프레임워크|![pytest](https://img.shields.io/badge/Pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white)|
|웹 자동화|![selenium](https://img.shields.io/badge/selenium-0A9EDC?style=for-the-badge&logo=selenium&logoColor=white)|
|협업 툴|![GitLab](https://img.shields.io/badge/GitLab-FC6D26?style=for-the-badge&logo=GitLab&logoColor=white)|
|CI 툴|![jenkins](https://img.shields.io/badge/jenkins-D24939?style=for-the-badge&logo=jenkins&logoColor=white)|


## ⚙️ 주요 기능
### 1. 계정
- 로그인/로그아웃
- 마이페이지

### 2. 채팅 히스토리
- 새 채팅 시작
- 히스토리 검색
- 대화 목록
- 히스토리 타이틀 수정/삭제

### 3. 채팅 기본기능
- AI 대화
- 클립보드 복사
- 응답 메시지 피드백 
- 메시지 수정
- 최근 메시지로 이동

### 4. 채팅 고급기능
- 파일 업로드
- 심층조사
- 구글검색
- PPT 생성
- 퀴즈 생성
- 이미지 생성

### 5. 맞춤화 기능
- 커스텀 에이전트  
 ㄴ 생성  
 ㄴ 조회  
 ㄴ 수정/삭제  
 ㄴ 공개범위 및 권한  

## 🚀 시작하기
### 1. 필수 요구사항
- Python 3.13+ (권장: 3.14)
- pip (Python 패키지 관리자)
- 가상 환경(venv) 권장

### 2. 설치 및 실행 방법
1) 사전 준비
- Windows
  ```
  # 가상 환경 생성
  python -m venv venv 

  # 활성화
  venv\Scripts\activate

  # 패키지 설치
  pip install -r requirements.txt
  ```
- Mac
  ```
  # 가상 환경 생성
  python3 -m venv venv

  # 활성화
  source venv/bin/activate

  # 패키지 설치
  pip install -r requirements.txt
  ```
2) 실행 방법
   ```
   # 모든 테스트 실행
   pytest
   ```

## 📁 프로젝트 구조
```
project_root/
├── reports/             # 테스트 실행 후 생성된 보고서 및 로그 저장 디렉토리
│   ├── logs/
│   └── screenshots/
├── src/                 # 자동화 프레임워크의 소스 코드
│   ├── pages/           # Page Object 클래스 (UI 요소 및 메서드 정의)
│   │   ├── __init__.py
│   │   └── account_page.py
│   │   └── agent_page.py
│   │   └── base_page.py    
│   │   └── chat_page.py
│   │   └── chat_plus_page.py
│   │   └── history_page.py
│   │   └── login_page.py
│   │   └── main_page.py
│   ├── resource/        # 테스트 데이터 및 기타 리소스 파일
│   │   ├── test_upload_file.txt 
│   │   └── test_zip.zip          
│   ├── utils/           # 공통 유틸리티 함수 및 헬퍼 모듈
│   │   ├── __init__.py
│   │   └── locator.py
├── tests/               # 실제 테스트 케이스 구현 디렉토리 (pytest 테스트 코드)
│   ├── __init__.py      
│   ├── test_account.py  
│   ├── test_agent.py
│   ├── test_chat_plus.py
│   ├── test_chat.py
│   └── test_history.py
├── conftest.py          # pytest fixture 및 공통 설정 정의
├── Dockerfile           # 테스트 자동화를 위한 Docker 실행 환경 정의
├── Jenkinsfile          # Jenkins CI/CD 파이프라인 정의 파일
├── pytest.ini           # pytest 설정 파일 (테스트 옵션 지정)
├── README.md            # 프로젝트 설명 및 사용법
└── requirements.txt     # Python 의존성 패키지 목록
```
## 📈 향후 개선 계획
- Jira 연동을 통한 이슈 트래킹 자동화
- 테스트 결과 자동 보고(Allure Report, Slack 알림)
- Jenkins 기반 CI/CD 고도화
- 테스트 시나리오 확장 및 자동화 커버리지 증가

