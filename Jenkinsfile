pipeline {
    agent any

    environment {
        DEPLOY_DIR = '/var/www/44.244.230.69.nip.io/html'
    }

    stages {
        stage('Checkout') {
            steps {
                git branch: 'main', url: 'https://github.com/Mohteshim-max/construction-management.git'
            }
        }

        stage('Build') {
            steps {
                // e.g. for a static site there's nothing to build
                // for Node.js: sh 'npm install && npm run build'
                echo 'Build step (customize based on your app)'
            }
        }

        stage('Deploy') {
            steps {
                sh """
                    sudo rm -rf ${DEPLOY_DIR}/*
                    sudo cp -r ./* ${DEPLOY_DIR}/
                    sudo systemctl reload nginx
                """
            }
        }
    }

    post {
        success {
            echo 'Deployment successful ✅'
        }
        failure {
            echo 'Build failed ❌'
        }
    }
}
