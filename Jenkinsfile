pipeline {
    agent any

    environment {
        PYTHONUNBUFFERED = '1'
        VENV_DIR = '.venv'
    }

    stages {


        stage('Set up Python Environment') {
            steps {
                echo "가상환경 생성 및 의존성 설치중..."
                sh '''
                    python3 -m venv $VENV_DIR
                    . $VENV_DIR/bin/activate
                    pip install --upgrade pip
                    pip install -r requirements.txt || true
                '''
            }
        }

        stage('Run Tests') {
            steps {
                echo "테스트 실행 중..."
                sh '''
                    . $VENV_DIR/bin/activate

                    sudo rm /usr/local/bin/chromedriver || true
                    pytest tests/test_sample.py --maxfail=3 --disable-warnings -v --junitxml=test_results.xml
                '''
            }
            post {
                always {
                    junit 'test_results.xml'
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
