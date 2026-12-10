# Secure DevSecOps Pipeline

A secure CI/CD pipeline integrating automated testing, Docker image vulnerability scanning, and static code analysis.

## Project Overview

This project demonstrates how security can be integrated into the software development lifecycle (DevSecOps).

A simple REST API built with Python and FastAPI is used to demonstrate automated security checks and continuous integration through GitHub Actions.

## Architecture

The pipeline is triggered automatically whenever code is pushed to the `main` branch or a pull request targets `main`.

The workflow includes three main stages:

1. **Python Tests**
   - Install project dependencies.
   - Execute automated tests using Pytest.
   - Verify API endpoints and expected responses.

2. **Docker Build & Security Scan**
   - Build a Docker image of the application.
   - Scan the image for HIGH and CRITICAL vulnerabilities using Trivy.
   - Display detected vulnerabilities in the pipeline logs.

3. **SonarQube Code Analysis**
   - Analyze source code quality.
   - Detect potential bugs and security issues.
   - Evaluate code maintainability.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| FastAPI | REST API framework |
| Pytest | Automated testing |
| Docker | Application containerization |
| GitHub Actions | CI/CD automation |
| Trivy | Docker image vulnerability scanning |
| SonarQube Cloud | Static code analysis |

## Project Structure

```text
secure-devsecops-pipeline/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── app.py
├── test_app.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── sonar-project.properties
└── README.md
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message |
| GET | `/health` | Application health check |
| GET | `/users/{user_id}` | Retrieve a user by ID |

## Run Locally

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Start the API

```bash
uvicorn app:app --reload
```

The API will be available at:

`http://127.0.0.1:8000`

Interactive API documentation:

`http://127.0.0.1:8000/docs`

### 3. Run automated tests

```bash
pytest -v
```

## Security Integration

The project integrates security checks directly into the CI/CD workflow:

- Automated source code analysis with SonarQube Cloud.
- Container vulnerability detection with Trivy.
- Automated testing before Docker image scanning.

## Learning Objectives

- Understand DevSecOps principles.
- Automate software testing and security checks.
- Containerize a Python application.
- Integrate vulnerability scanning into CI/CD.
- Improve source code quality and security.

## Author

Engineering student specializing in Cloud Security.

**Project:** Secure DevSecOps Pipeline  
**Focus:** CI/CD Automation, Application Security
