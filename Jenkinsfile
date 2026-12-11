
pipeline {
    agent any

    environment {
        DOCKER_IMAGE = 'apiwatch:1.0'
        KUBECONFIG = 'C:\\Users\\vmanj\\.kube\\config'
    }

    stages {

        stage('1. Checkout SCM') {
            steps {
                checkout scm
            }
        }

        stage('2. Install Dependencies') {
            steps {
                bat 'python -m pip install -r requirements.txt'
            }
        }

        stage('3. Application Build & Test') {
            steps {
                bat 'python -m pytest -v'
            }
        }

        stage('4. Build Docker Image') {
            steps {
                bat '"C:\\Users\\vmanj\\AppData\\Local\\Programs\\DockerDesktop\\resources\\bin\\docker.exe" build -t %DOCKER_IMAGE% .'
            }
        }

        stage('5. Deploy to Kubernetes') {
            steps {
                bat '"C:\\Users\\vmanj\\AppData\\Local\\Programs\\DockerDesktop\\resources\\bin\\kubectl.exe" apply -f deployment.yaml'
                bat '"C:\\Users\\vmanj\\AppData\\Local\\Programs\\DockerDesktop\\resources\\bin\\kubectl.exe" apply -f service.yaml'
            }
        }

        stage('6. Verify Deployment') {
            steps {
                bat '"C:\\Users\\vmanj\\AppData\\Local\\Programs\\DockerDesktop\\resources\\bin\\kubectl.exe" rollout status deployment/apiwatch'
                bat '"C:\\Users\\vmanj\\AppData\\Local\\Programs\\DockerDesktop\\resources\\bin\\kubectl.exe" get pods -l app=apiwatch'
                bat '"C:\\Users\\vmanj\\AppData\\Local\\Programs\\DockerDesktop\\resources\\bin\\kubectl.exe" get services apiwatch-service'
            }
        }
    }
}
