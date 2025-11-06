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

### Chrome 다운로드
RUN apt-get update && apt-get install -y -f && \
    ## 위와 같음 -f는 fix broken 깨진 의존성이 있으면 재설치합니다.
    wget -q https://dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb && \
    ## 다운로드 과정을 출력하지 않고 구글 크롬을 받아옵니다.
    apt-get install -y ./google-chrome-stable_current_amd64.deb && \
    ## 필요한 의존성 자동 설치
    rm google-chrome-stable_current_amd64.deb && \
    ## 설치에 필요했던 파일 삭제
    ln -s /usr/bin/google-chrome-stable /usr/bin/google-chrome || true
    ## Chrome 원본 바로가기 만듭니다.
### Chrome 및 ChromeDriver 버전 고정 설치 (142.0.7444.59)
# 나중에 버전을 변경하려면 이 CHROME_VERSION 값만 수정하면 됩니다.
ENV CHROME_VERSION="142.0.7444.61"
ENV CFT_URL="https://storage.googleapis.com/chrome-for-testing-public/${CHROME_VERSION}/linux64"

### Chrome Driver를 설치하고, 최신 버전과 매칭합니다.
RUN wget -q https://chromedriver.storage.googleapis.com/LATEST_RELEASE -O /tmp/latest_chromedriver_version && \
    ## Chrome Driver를 설치합니다.
    DRIVER_VERSION=$(cat /tmp/latest_chromedriver_version) && \
    ## 읽어온 버전을 변수에 저장합니다.
    echo "ChromeDriver version: $DRIVER_VERSION" && \
    ## 설치될 드라이버 버전을 터미널에 출력합니다.
    wget -q "https://chromedriver.storage.googleapis.com/${DRIVER_VERSION}/chromedriver_linux64.zip" && \
    ## 위의 변수를 URL 중간에 넣어서 필요한 버전의 드라이버를 설치합니다.
    unzip chromedriver_linux64.zip && \
    ## 다운로드한 .zip 파일의 압축을 풉니다.
    mv chromedriver /usr/local/bin/ && \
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
    chmod +x /usr/local/bin/chromedriver && \
    mv chromedriver-linux64/chromedriver /usr/local/bin/ && \
    ## 파일에 실행 권한을 부여합니다.
    rm chromedriver_linux64.zip /tmp/latest_chromedriver_version
    ## 설치 파일을 삭제합니다.

    chmod +x /usr/local/bin/chromedriver && \
    \
    ## 설치 파일들을 삭제합니다.
    rm *.zip && \
    rm -rf chrome-linux64 chromedriver-linux64

### Jenkins 플러그인을 설치합니다.
RUN jenkins-plugin-cli --plugins \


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
