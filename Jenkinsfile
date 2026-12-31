pipeline {
  agent any
  stages {
    stage('Checkout') {
      steps { checkout scm }
    }
    stage('Install') {
      steps {
        sh 'python -m venv myvenv'
        sh 'source myenv/Notebook/activate && pip install -r requirements.txt'
      }
    }
    stage('Run tests') {
      steps {
        // aquí podrías ejecutar notebook que validen la conexión o pruebas unitarias
        sh ''source myenv/Notebook/activate && python -m pip install pytest && pytest -q || true'
      }
    }
  }
}
