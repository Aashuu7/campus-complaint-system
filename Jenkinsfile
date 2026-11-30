
pipeline {
    agent any

    stages {
        stage('Environment Check') {
            steps {
                echo 'Starting CampusCare CI/CD Pipeline'
                sh 'python3 --version'
                sh 'docker --version'

pipeline {
    agent any

    stages {
        stage('Environment Check') {
            steps {
                echo 'Starting CampusCare CI/CD Pipeline'
                sh 'python3 --version'
                sh 'docker --version'
            }
        }

        stage('Install Dependencies') {
            steps {
                sh '''
                    python3 -m venv .venv-ci
                    .venv-ci/bin/pip install -r requirements.txt
                '''
            }
        }

        stage('Run Tests') {
            steps {
                sh '.venv-ci/bin/python -m pytest -v'
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t campuscare:jenkins .'
            }
        }
    }
}
            }
        }

        stage('Install Dependencies') {
            steps {
                sh '''
                    python3 -m venv .venv-ci
                    .venv-ci/bin/pip install -r requirements.txt
                '''
            }
        }

        stage('Run Tests') {
            steps {
                sh '.venv-ci/bin/python -m pytest -v'
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t campuscare:jenkins .'
            }
        }
    }
}
pipeline {
    agent any

    stages {
        stage('Environment Check') {
            steps {
                echo 'Starting CampusCare CI/CD Pipeline'
                sh 'python3 --version'
                sh 'docker --version'
            }
        }

        stage('Install Dependencies') {
            steps {
                sh '''
                    python3 -m venv .venv-ci
                    .venv-ci/bin/pip install -r requirements.txt
                '''
            }
        }

        stage('Run Tests') {
            steps {
                sh '.venv-ci/bin/python -m pytest -v'
            }
        }
    }
}
