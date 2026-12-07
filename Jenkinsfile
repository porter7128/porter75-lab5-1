pipeline {
    agent any

    environment {
        DOCKER_CREDENTIALS_ID = 'roseaw-dockerhub'
        DOCKER_IMAGE          = 'cithit/porter75'
        IMAGE_TAG             = "lab5-1-build-${BUILD_NUMBER}"
        GITHUB_URL            = 'https://github.com/porter7128/porter75-lab5-1'
        KUBECONFIG            = credentials('porter75-225')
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
                withCredentials([usernamePassword(credentialsId: "${DOCKER_CREDENTIALS_ID}", usernameVariable: 'REG_USER', passwordVariable: 'REG_PASS')]) {
                    sh '''
                        docker build -t ${DOCKER_IMAGE}:${IMAGE_TAG} .
                        echo "$REG_PASS" | docker login -u "$REG_USER" --password-stdin
                        docker push ${DOCKER_IMAGE}:${IMAGE_TAG}
                    '''
                }
            }
        }

        stage('Deploy to Rancher') {
            steps {
                sh '''
                    kubectl set image deployment/lab5-1-app \
                        lab5-1-app=${DOCKER_IMAGE}:${IMAGE_TAG} \
                        -n default
                    kubectl rollout status deployment/lab5-1-app -n default --timeout=120s
                '''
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