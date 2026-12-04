pipeline {
    agent any

    options {
        skipDefaultCheckout()
        disableConcurrentBuilds()
    }

    stages {

        stage('Clonage') {
            steps {
                checkout scm
            }
        }

        stage('Setup') {
            steps {
                sh '''
                    python3 -m venv venv
                    venv/bin/pip install --no-cache-dir --upgrade pip
                    venv/bin/pip install --no-cache-dir -r requirements.txt
                '''
            }
        }

        stage('Tests unitaires') {
            steps {
                sh 'venv/bin/python -m pytest tests/ -v'
            }
        }

        stage('SAST - Bandit') {
            steps {
                script {
                    int result = sh(
                        script: 'venv/bin/bandit -r src/ -ll',
                        returnStatus: true
                    )

                    if (result == 1) {
                        unstable('Bandit: security findings detected')
                    } else if (result != 0) {
                        error('Bandit execution failed')
                    }
                }
            }
        }

        stage('Secrets Scan - Gitleaks') {
            steps {
                sh 'gitleaks detect -s . -v --redact'
            }
        }

        stage('Docker Build + Scan') {
            steps {
                sh '''
                    docker build -t mon_app:latest .

                    docker run --rm \
                      -v /var/run/docker.sock:/var/run/docker.sock \
                      -v trivy-cache:/root/.cache/ \
                      aquasec/trivy:latest image \
                      --timeout 15m \
                      --scanners vuln \
                      --skip-db-update \
                      mon_app:latest
                '''
            }
        }

        stage('DAST - OWASP ZAP') {
            steps {
                script {
                    int result = sh(
                        script: '''
                            venv/bin/python src/app.py &
                            APP_PID=$!
                            trap 'kill "$APP_PID" 2>/dev/null || true' EXIT

                            sleep 5
                            curl -fsS http://localhost:5000

                            docker run --rm --network host \
                              ghcr.io/zaproxy/zaproxy:stable \
                              zap-baseline.py -t http://localhost:5000
                        ''',
                        returnStatus: true
                    )

                    if (result == 2) {
                        unstable('ZAP: security warnings detected')
                    } else if (result != 0) {
                        error('ZAP scan failed')
                    }
                }
            }
        }

        stage('Clean') {
            steps {
                sh 'rm -rf venv'
            }
        }
    }

    post {
        always {
            sh 'rm -rf venv'
        }

        success {
            echo 'Pipeline DevSecOps reussi'
        }

        unstable {
            echo 'Pipeline termine avec avertissements de securite'
        }

        failure {
            echo 'Pipeline echoue'
        }
    }
}
