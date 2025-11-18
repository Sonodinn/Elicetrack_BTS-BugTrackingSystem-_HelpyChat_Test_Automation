FROM jenkins/jenkins:lts
# #Docker 허브의 Jenkins lts 이미지를 불러옴
USER root

### 필수 패키지 설치
RUN apt-get update && \
    ## Python, Git, 기타 도구 설치
    apt-get install -y \
    python3 python3-pip python3-venv \
    git \
    curl wget unzip gnupg2 ca-certificates \
    --no-install-recommends && \
    \
    ## Google Chrome 설치 로직 (저장소 추가)
    curl -fsSL https://dl.google.com/linux/linux_signing_key.pub | gpg --dearmor -o /usr/share/keyrings/google-chrome-keyring.gpg && \
    echo "deb [arch=amd64 signed-by=/usr/share/keyrings/google-chrome-keyring.gpg] http://dl.google.com/linux/chrome/deb/ stable main" > /etc/apt/sources.list.d/google-chrome.list && \
    \
    ## 저장소 추가 후 다시 업데이트 및 Chrome 설치
    apt-get update && \
    apt-get install -y google-chrome-stable --no-install-recommends && \
    \
    ## 설치가 끝나고 사용하지 않는 설치파일 및 캐시 삭제
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*

## ----------------------------------------------------------------
## 2. Chrome Driver 설치
## ----------------------------------------------------------------
## 이 로직은 설치된 Chrome 버전을 확인해야 하므로 별도 단계로 유지하는 것이 좋습니다.
RUN CHROME_MAJOR_VERSION=$(google-chrome --version | cut -d ' ' -f 3 | cut -d '.' -f 1) && \
    ## 현재 설치된 Chrome의 주(Major) 버전을 확인합니다.
    CHROMEDRIVER_URL="https://googlechromelabs.github.io/chrome-for-testing/LATEST_RELEASE_${CHROME_MAJOR_VERSION}" && \
    ## 해당 주 버전에 맞는 최신 ChromeDriver 버전을 찾기 위한 URL을 구성합니다.
    CHROME_DRIVER_VERSION=$(curl -sS ${CHROMEDRIVER_URL}) && \
    ## 최신 버전을 다운로드합니다.
    wget https://storage.googleapis.com/chrome-for-testing-public/${CHROME_DRIVER_VERSION}/linux64/chromedriver-linux64.zip -O /tmp/chromedriver.zip && \
    ## 압축을 해제하고 실행 가능한 위치로 이동합니다.
    unzip /tmp/chromedriver.zip -d /usr/local/bin/ && \
    mv /usr/local/bin/chromedriver-linux64/chromedriver /usr/local/bin/ && \
    ## 임시 파일 및 디렉토리를 정리합니다.
    rm -rf /usr/local/bin/chromedriver-linux64 /tmp/chromedriver.zip && \
    ## 실행 권한을 부여합니다.
    chmod +x /usr/local/bin/chromedriver

## 3. 필요 젠킨스 플러그인 설치
RUN jenkins-plugin-cli --plugins \
    git \
    gitlab-plugin \
    workflow-aggregator \
    credentials-binding \
    junit 

USER jenkins

### Chrome 드라이버 설치 (위치 이동 및 정리)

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

#----------------컨테DDI 컨테이너 다시 시작하기----------------------
# docker start qa1_team-jenkins

# 크롬 특정 버전 명시후 진행
# 크롬드라이버 구문 넣기
# 이미지레이어 다운로드를 받아 쌓아 올려가는 방식임
# 도커파일 작성할 때
# 앞으로 바뀌지 않을 것들을 선행시켜서