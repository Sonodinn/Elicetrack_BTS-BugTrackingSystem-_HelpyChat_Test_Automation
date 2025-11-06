FROM jenkins/jenkins:lts
#Docker 허브의 Jenkins lts 이미지를 불러옴
USER root

### 필수 패키지를 설치합니다.
RUN apt-get update && apt-get install -y \
    ## 설치할 소프트웨어 목록 최신화, 설치
    python3 python3-pip python3-venv \
    ## Python3 를 설치하고 python 라이브러리, 가상환경을 만듭니다.
    git \
    ## Gitlab 소스 코드를 받아오기 위해 Git을 설치합니다.
    curl wget unzip gnupg2 ca-certificates \
    ## 웹에서 파일을 다운로드 하기 위해 패키지를 가져옵니다.
    fonts-liberation libu2f-udev xvfb \
    ## 셀레니움,Chrome Driver 사용시 충돌 방지
    && apt-get clean && rm -rf /var/lib/apt/lists/*
    ## 설치가 끝나고 사용하지 않는 설치파일 삭제합니다.

### Chrome 및 ChromeDriver 버전 고정 설치 (142.0.7444.59)
# 나중에 버전을 변경하려면 이 CHROME_VERSION 값만 수정하면 됩니다.
ENV CHROME_VERSION="142.0.7444.61"
ENV CFT_URL="https://storage.googleapis.com/chrome-for-testing-public/${CHROME_VERSION}/linux64"

RUN \
    ## Chrome 다운로드
    wget -q ${CFT_URL}/chrome-linux64.zip && \
    ## ChromeDriver 다운로드
    wget -q ${CFT_URL}/chromedriver-linux64.zip && \
    \
    ## Chrome 압축 해제 및 설치
    unzip chrome-linux64.zip && \
    mv chrome-linux64/* /usr/bin/ && \
    ## Chrome 원본 바로가기 만듭니다.
    ln -s /usr/bin/chrome /usr/bin/google-chrome || true && \
    \
    ## ChromeDriver 압축 해제 및 설치
    unzip chromedriver-linux64.zip && \
    ## usr/local/bin/ 디렉토리로 실행 파일을 이동시킵니다.
    mv chromedriver-linux64/chromedriver /usr/local/bin/ && \
    ## 파일에 실행 권한을 부여합니다.
    chmod +x /usr/local/bin/chromedriver && \
    \
    ## 설치 파일들을 삭제합니다.
    rm *.zip && \
    rm -rf chrome-linux64 chromedriver-linux64

### Jenkins 플러그인을 설치합니다.
RUN jenkins-plugin-cli --plugins \
    "git" \
    "workflow-aggregator" \
    "credentials-binding" \
    "junit"

### 파이썬 환경 세팅입니다.

USER jenkins

#### 아래의 명령어를 터미널에 입력하시면 도커 이미지 빌드, 로컬 젠킨스 실행 가능합니다.


#----------------공용 Jenkins 이미지 빌드--------------------
# docker build -t qa1_team-jenkins:lts .
# (팀원이 apt 오류가 난다면: docker build -t qa1_team-jenkins:lts --no-cache .)

#----------------로컬 Jenkins 실행-------------------------
# docker run -d -p 8080:8080 -p 50000:50000 \
#     -v jenkins_home:/var/jenkins_home \
#     --name qa1_team-jenkins qa1_team-jenkins:lts

#----------------컨테이너 멈추기-----------------------------
# docker stop qa1_team-jenkins

#----------------컨테이너 다시 시작하기----------------------
# docker start qa1_team-jenkins