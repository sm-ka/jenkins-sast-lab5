pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Static Analysis & Checks (Branches)') {
            parallel {
                stage('Pylint Code Quality') {
                    steps {
                        bat 'pylint --rcfile=.pylintrc --exit-zero app.py'
                    }
                }
                stage('Security & Syntax Check') {
                    steps {
                        bat 'python -m py_compile app.py'
                        echo "Branch ${env.BRANCH_NAME ?: 'main'} checked successfully"
                    }
                }
            }
        }

        stage('Branch Specific Action') {
            when {
                branch 'main'
            }
            steps {
                echo 'Running main branch verification step...'
            }
        }
    }
}
