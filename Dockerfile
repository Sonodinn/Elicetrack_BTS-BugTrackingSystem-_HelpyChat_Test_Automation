FROM jenkins/jenkins:lts
# #Docker 허브의 Jenkins lts 이미지를 불러옴
USER root

### 필수 패키지 설치
RUN apt-get update && apt-get install -y \
    ## 설치할 소프트웨어 목록 최신화, 설치
    python3 python3-pip python3-venv \
    ## Python3 를 설치하고 python 라이브러리, 가상환경을 만듭니다.
    git \
    ## Gitlab 소스 코드를 받아오기 위해 Git을 설치합니다.
    curl wget unzip gnupg2 && \
    ## 웹에서 파일을 다운로드 하기 위해 패키지를 가져옵니다.
    apt-get clean
     ## 설치가 끝나고 사용하지 않는 설치파일 삭제합니다.

### 필요 젠킨스 플러그인 설치
RUN jenkins-plugin-cli --plugins \
    git \
    gitlab-plugin \
    workflow-aggregator \
    credentials-binding \
    junit 

USER jenkins

### Chrome 브라우저 설치
RUN wget https://dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb && \
    ## 최신 stable 버전으로 받아옴
    apt-get install -y ./google-chrome-stable_current_amd64.deb && \
    ## 필요 의존성 알아서 받아옴
    rm google-chrome-stable_current_amd64.deb
    ## 설치 파일 삭제합니다.

### Chrome 드라이버 설치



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

# 크롬 특정 버전 명시후 진행
# 크롬드라이버 구문 넣기
# 이미지레이어 다운로드를 받아 쌓아 올려가는 방식임
# 도커파일 작성할 때
# 앞으로 바뀌지 않을 것들을 선행시켜서 