pipeline {
    agent any

    environment {
        IMAGE_NAME = "your-registry-user/lab5-1-app"
        IMAGE_TAG  = "${BUILD_NUMBER}"
    }

    stages {
        stage('Static Code Testing') {
            steps {
                sh '''
                    export PATH="$HOME/.local/bin:$PATH"
                    python3 -m pip install --break-system-packages flake8 || python3 -m pip install flake8
                    python3 -m flake8 . --count --select=E9,F63,F7,F82 --show-source --statistics
                '''
            }
        }

        stage('Docker Build') {
            steps {
                sh '''
                    docker build -t ${IMAGE_NAME}:${IMAGE_TAG} -t ${IMAGE_NAME}:latest .
                '''
            }
        }

        stage('Deploy to Rancher') {
            steps {
                sh '''
                    echo "Deploying ${IMAGE_NAME}:${IMAGE_TAG} to Rancher..."
                '''
            }
        }
    }

    post {
        success {
            echo "Pipeline succeeded."
        }
        failure {
            echo "Pipeline failed."
        }
    }
}
