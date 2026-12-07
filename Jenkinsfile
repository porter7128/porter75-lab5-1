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
                    cat <<EOF | kubectl apply -n default -f -
apiVersion: apps/v1
kind: Deployment
metadata:
  name: lab5-1-app
  namespace: default
spec:
  replicas: 1
  selector:
    matchLabels:
      app: lab5-1-app
  template:
    metadata:
      labels:
        app: lab5-1-app
    spec:
      containers:
        - name: lab5-1-app
          image: ${DOCKER_IMAGE}:${IMAGE_TAG}
          ports:
            - containerPort: 5000
---
apiVersion: v1
kind: Service
metadata:
  name: lab5-1-app
  namespace: default
spec:
  selector:
    app: lab5-1-app
  ports:
    - protocol: TCP
      port: 80
      targetPort: 5000
EOF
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