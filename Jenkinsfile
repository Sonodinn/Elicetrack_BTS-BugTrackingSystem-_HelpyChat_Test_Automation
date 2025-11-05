pipeline {
    agent any

    environment {
        PYTHONUNBUFFERED = '1'
        VENV_DIR = '.venv'
    }

    stages {

        stage('Checkout') {
            steps {
                echo "코드 가져오는 중..."
                git branch: 'main', url: 'https://kdt-gitlab.elice.io/qa_track/class_02/qa-project1/team_1/bts_team1.git'
            }
        }

        stage('Set up Python Environment') {
            steps {
                echo "가상환경 생성 및 의존성 설치중..."
                sh '''
                    python3 -m venv $VENV_DIR
                    source $VENV_DIR/bin/activate
                    pip install --upgrade pip
                    pip install -r requirements.txt || true
                '''
            }
        }

        stage('Run Tests') {
            steps {
                echo "테스트 실행 중..."
                sh '''
                    source $VENV_DIR/bin/activate
                    pytest tests/test_sample.py --maxfail=3 --disable-warnings -v --junitxml=results.xml
                '''
            }
            post {
                always {
                    junit 'results.xml'
                }
            }
        }

    }

    post {
        success {
            echo "✅ 테스트성공"
        }
        failure {
            echo "❌ 테스트실패."
        }
    }
}
