pipeline {
    agent any

    environment {
        IMAGE_NAME = "porter75/lab5-1-app"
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
                withCredentials([usernamePassword(credentialsId: 'dockerhub-creds', usernameVariable: 'REG_USER', passwordVariable: 'REG_PASS')]) {
                    sh '''
                        docker build -t ${IMAGE_NAME}:${IMAGE_TAG} -t ${IMAGE_NAME}:latest .
                        echo "$REG_PASS" | docker login -u "$REG_USER" --password-stdin
                        docker push ${IMAGE_NAME}:${IMAGE_TAG}
                        docker push ${IMAGE_NAME}:latest
                    '''
                }
            }
        }

        stage('Deploy to Rancher') {
            steps {
                withCredentials([file(credentialsId: 'rancher-kubeconfig', variable: 'KUBECONFIG')]) {
                    sh '''
                        kubectl set image deployment/lab5-1-app \
                            lab5-1-app=${IMAGE_NAME}:${IMAGE_TAG} \
                            -n default
                        kubectl rollout status deployment/lab5-1-app -n default --timeout=120s
                    '''
                }
            }
        }
    }

    post {
        success {
            echo "Deployed ${IMAGE_NAME}:${IMAGE_TAG} to porter75-fl26."
        }
        failure {
            echo "Pipeline failed. Inspect console output for details."
        }
    }
}