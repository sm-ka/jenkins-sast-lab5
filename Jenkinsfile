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
                        bat '"C:\\msys64\\ucrt64\\bin\\python.exe" -m pylint --rcfile=.pylintrc --exit-zero app.py'
                    }
                }
                stage('Security & Syntax Check') {
                    steps {
                        bat '"C:\\msys64\\ucrt64\\bin\\python.exe" -m py_compile app.py'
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
