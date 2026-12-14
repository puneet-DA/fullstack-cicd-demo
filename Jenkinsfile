pipeline {
    agent any

    environment {
        EC2_HOST = "ubuntu@"54.167.192.217"
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build Test Image') {
            steps {
                sh 'docker build -t app-test:${BUILD_NUMBER} ./app'
            }
        }

        stage('Run Unit Tests') {
            steps {
                sh 'docker run --rm app-test:${BUILD_NUMBER} pytest -v'
            }
        }

        stage('Deploy to Production') {
            when {
                branch 'main'
            }
            steps {
                sshagent(credentials: ['ec2-deploy-ssh']) {
                    sh '''
                        ssh -o StrictHostKeyChecking=no ${EC2_HOST} '
                            cd ~/fullstack-cicd-demo &&
                            git pull origin main &&
                            docker compose up -d --build
                        '
                        sleep 3
                        curl -f http://<YOUR_EC2_PUBLIC_IP>/health
                    '''
                }
            }
        }
    }

    post {
        always {
            sh 'docker rmi app-test:${BUILD_NUMBER} || true'
        }
    }
}
