pipeline {
    agent any

    environment {
        VENV_DIR = '.venv'
        VIRTUAL_DISPLAY_ARGS = '-screen 0 1920x1080x24'
    }

    stages {
        stage('Clean Workspace') {
            steps {
                // 작업 공간의 모든 파일을 삭제합니다.
                cleanWs() 
            }
        }
        stage('Checkout') {
            steps {
                echo '코드 가져오는 중...'
                script {
                    def branchToCheckout = env.BRANCH_NAME ?: 'SWJ' 
                    
                    git url: 'https://kdt-gitlab.elice.io/qa_track/class_02/qa-project1/team_1/bts_team1.git', 
                        branch: branchToCheckout,
                        credentialsId: 'fd47e6c0-3fa5-480e-81e0-5bf681800e21' 
                }
            }
        } // stage('Checkout') 닫기

        stage('Set up Python Environment') {
            steps {
                echo "가상환경 생성 및 의존성 설치중..."
                sh '''
                    python3 -m venv $VENV_DIR
                    . $VENV_DIR/bin/activate
                    pip install --upgrade pip
                    pip install -r requirements.txt
                '''
            }
        }

        stage('Run Tests') {
            steps {
                echo "테스트 실행 중..."
                withEnv(['CI_MODE=true']) {
                    sh '''
                    . $VENV_DIR/bin/activate
                    xvfb-run --auto-servernum --server-args="$VIRTUAL_DISPLAY_ARGS" \
                        pytest tests/test_chat_plus.py --maxfail=3 --disable-warnings -v --junitxml=test_results.xml
                    '''
                }
            }
            post {
                always {
                    junit 'test_results.xml'
                }
            }
        }

    } // stages 닫기

    post {
        success {
            echo "✅ 테스트 성공."
        }
        failure {
            echo "❌ 테스트 실패."
        }
    }

} // pipeline 닫기