
pipeline {
    agent any

    environment {
        DOCKER_IMAGE = 'aisirim/apiwatch:1.0'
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

        stage('4. Build & Tag Docker Image') {
            steps {
                bat '"C:\\Users\\vmanj\\AppData\\Local\\Programs\\DockerDesktop\\resources\\bin\\docker.exe" build -t %DOCKER_IMAGE% .'
            }
        }

        stage('5. Push Image to Docker Hub') {
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'dockerhub-credentials',
                    usernameVariable: 'DOCKERHUB_USERNAME',
                    passwordVariable: 'DOCKERHUB_PASSWORD'
                )]) {
                    bat '''
                        @echo off
                        echo %DOCKERHUB_PASSWORD% | "C:\\Users\\vmanj\\AppData\\Local\\Programs\\DockerDesktop\\resources\\bin\\docker.exe" login -u %DOCKERHUB_USERNAME% --password-stdin
                        if errorlevel 1 exit /b 1
                    '''

                    bat '"C:\\Users\\vmanj\\AppData\\Local\\Programs\\DockerDesktop\\resources\\bin\\docker.exe" push %DOCKER_IMAGE%'
                }
            }
        }

        stage('6. Deploy to Kubernetes') {
            steps {
                bat '"C:\\Users\\vmanj\\AppData\\Local\\Programs\\DockerDesktop\\resources\\bin\\kubectl.exe" apply -f deployment.yaml'
                bat '"C:\\Users\\vmanj\\AppData\\Local\\Programs\\DockerDesktop\\resources\\bin\\kubectl.exe" apply -f service.yaml'
            }
        }

        stage('7. Verify Deployment') {
            steps {
                bat '"C:\\Users\\vmanj\\AppData\\Local\\Programs\\DockerDesktop\\resources\\bin\\kubectl.exe" rollout status deployment/apiwatch'
                bat '"C:\\Users\\vmanj\\AppData\\Local\\Programs\\DockerDesktop\\resources\\bin\\kubectl.exe" get pods -l app=apiwatch'
                bat '"C:\\Users\\vmanj\\AppData\\Local\\Programs\\DockerDesktop\\resources\\bin\\kubectl.exe" get services apiwatch-service'
            }
        }
    }
}
