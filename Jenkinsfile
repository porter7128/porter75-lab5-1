pipeline {
    agent any

    environment {
        IMAGE_NAME = "your-registry-user/lab5-1-app"
        IMAGE_TAG  = "${BUILD_NUMBER}"
    }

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
                    echo "$REGISTRY_PASS" | docker login -u "$REGISTRY_USER" --password-stdin
                    docker push ${IMAGE_NAME}:${IMAGE_TAG}
                    docker push ${IMAGE_NAME}:latest
                '''
            }
        }

        stage('Deploy to Rancher') {
            steps {
                sh '''
                    export KUBECONFIG=/var/jenkins_home/kubeconfig-rancher.yaml
                    kubectl set image deployment/lab5-1-app \
                        lab5-1-app=${IMAGE_NAME}:${IMAGE_TAG} \
                        -n default
                    kubectl rollout status deployment/lab5-1-app -n default --timeout=120s
                '''
            }
        }
    }

    post {
        success {
            echo "Deployment succeeded for ${IMAGE_NAME}:${IMAGE_TAG}"
        }
        failure {
            echo "Pipeline failed. Inspect console output for the failing stage."
        }
    }
}