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

        stage('Run Specific Tests (SWJ)') {
            when {
                branch 'SWJ'
            }
            steps {
                echo "테스트 실행 중: SWJ 브랜치"
                withEnv(['CI_MODE=true']) {
                    sh '''
                    . $VENV_DIR/bin/activate
                    xvfb-run --auto-servernum --server-args="$VIRTUAL_DISPLAY_ARGS" \
                        python -m pytest -v tests/test.account.py \
                        -v --maxfail=30 --disable-warnings --junitxml=test_results_user_a.xml
                    '''
                }
            }
            post {
                always {
                    junit 'test_results_SWJ.xml'
                }
            }
        }
   
        stage('Run Specific Tests (LHJ)') {
            when {
                branch 'LHJ'
            }
            steps {
                echo "테스트 실행 중: User B의 특정 파일만 실행"
                withEnv(['CI_MODE=true']) {
                    sh '''
                    . $VENV_DIR/bin/activate
                    xvfb-run --auto-servernum --server-args="$VIRTUAL_DISPLAY_ARGS" \
                        python -m pytest -v tests/test_chat_plus.py tests/test_chat.py \
                        -v --maxfail=30 --disable-warnings --junitxml=test_results_user_b.xml
                    '''
                }
            }
            post {
                always {
                    junit 'test_results_LHJ.xml'
                }
            }
        }

        stage('Run Specific Tests (HTG)') {
            when {
                branch 'HTG'
            }
            steps {
                echo "테스트 실행 중: User B의 특정 파일만 실행"
                withEnv(['CI_MODE=true']) {
                    sh '''
                    . $VENV_DIR/bin/activate
                    xvfb-run --auto-servernum --server-args="$VIRTUAL_DISPLAY_ARGS" \
                        python -m pytest -v tests/test_agent.py tests/test_chat.py \
                        -v --maxfail=30 --disable-warnings --junitxml=test_results_user_b.xml
                    '''
                }
            }
            post {
                always {
                    junit 'test_results_HTG.xml'
                }
            }
        }
        
        stage('Run Specific Tests (KYJ)') {
            when {
                branch 'KYJ'
            }
            steps {
                echo "테스트 실행 중: User B의 특정 파일만 실행"
                withEnv(['CI_MODE=true']) {
                    sh '''
                    . $VENV_DIR/bin/activate
                    xvfb-run --auto-servernum --server-args="$VIRTUAL_DISPLAY_ARGS" \
                        python -m pytest -v tests/test_history.py \
                        -v --maxfail=30 --disable-warnings --junitxml=test_results_user_b.xml
                    '''
                }
            }
            post {
                always {
                    junit 'test_results_KYJ.xml'
                }
            }
        }
        stage('Run Full Regression Tests') {
            when {
                anyOf {
                    branch 'master'
                }
            }
            steps {
                echo "테스트 실행 중: 전체 테스트 스위트 실행"
                withEnv(['CI_MODE=true']) {
                    sh '''
                    . $VENV_DIR/bin/activate
                    xvfb-run --auto-servernum --server-args="$VIRTUAL_DISPLAY_ARGS" \
                        python -m pytest -v --maxfail=30 --disable-warnings --junitxml=test_results.xml
                    '''
                }
            }
            post {
                always {
                    junit 'test_results_master.xml'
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