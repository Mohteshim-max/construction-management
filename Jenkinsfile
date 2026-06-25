pipeline {

    agent any

    stages {

        stage('Clone') {
            steps {
                git 'https://github.com/Mohteshim-max/construction-management.git'
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t construction-app .'
            }
        }

        stage('Deploy Container') {
            steps {

                sh '''
                docker stop construction-container || true
                docker rm construction-container || true

                docker run -d \
                --name construction-container \
                -p 5001:5000 \
                construction-app
                '''
            }
        }
    }
}
