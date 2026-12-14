pipeline {
    agent any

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
                // If pytest returns non-zero, Jenkins stops here and skips Deploy
                sh 'docker run --rm app-test:${BUILD_NUMBER} pytest -v'
            }
        }

        stage('Deploy to Production') {
            when {
                branch 'main'
            }
            steps {
                sh 'docker compose up -d --build'
                sh 'sleep 3 && curl -f http://localhost/health'
            }
        }
    }

    post {
        always {
            sh 'docker rmi app-test:${BUILD_NUMBER} || true'
        }
    }
}
