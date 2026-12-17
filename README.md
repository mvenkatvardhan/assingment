# Wisecow Application – Docker, Kubernetes & CI/CD

## Project Overview

This project demonstrates containerization and Kubernetes deployment of the Wisecow application with automated CI/CD, HTTPS/TLS security, and Python-based monitoring utilities.

## Technologies Used

- Docker
- Kubernetes
- Minikube
- NGINX Ingress Controller
- GitHub Actions
- Python 3
- Git and GitHub
- TLS/SSL

## Project Objectives

1. Containerize the Wisecow application using Docker.
2. Deploy the application on Kubernetes.
3. Expose the application using Kubernetes Service and Ingress.
4. Configure secure HTTPS communication using TLS.
5. Automate image build and deployment through GitHub Actions.
6. Implement a Log File Analyzer using Python.
7. Implement an Application Health Checker using Python.

## Architecture

Browser → NGINX Ingress → Kubernetes Service → Wisecow Pod

## Docker Implementation

Build the Docker image:

```bash
docker build -t wisecow1:latest .
```

## Kubernetes Deployment

```bash
kubectl apply -f deployment.yaml
kubectl apply -f service.yaml
kubectl apply -f ingress.yaml
```

Verify resources:

```bash
kubectl get pods,svc,ingress
```

## HTTPS/TLS Configuration

The application is accessed locally using:

```text
https://wisecow.local:8443
```

The local HTTPS port is 8443 because port 443 is already occupied on the host machine.

## CI/CD Pipeline

GitHub Actions automates the application image build and deployment workflow.

See `.github/workflows/` for the pipeline configuration.

## Problem statement 2
## Log File Analyzer

The script analyzes Wisecow application logs and reports:

- Total log entries
- Total HTTP requests
- Endpoint request counts
- Errors and warnings

Collect logs:

```bash
kubectl logs deployment/wisecow-deployment > logs/wisecow.log
```

Execute:

```bash
python log_analyzer.py
```

## Application Health Checker

The health checker verifies:

- Wisecow HTTPS endpoint availability
- Kubernetes pod status
- Application health status

Execute:

```bash
python health_checker.py
```

## Screenshots and Execution Evidence

Screenshots are available in the `screenshots/` directory:

1. Wisecow application running
2. Kubernetes resources
3. HTTPS access
4. Log File Analyzer output
5. Application Health Checker output

## Project Structure

```text
.
├── .github/workflows/
├── Dockerfile
├── deployment.yaml
├── service.yaml
├── ingress.yaml
├── wisecow.sh
├── log_analyzer.py
├── health_checker.py
├── logs/
├── screenshots/
├── .gitignore
└── README.md
```

## Conclusion

This project demonstrates containerization, Kubernetes orchestration, CI/CD automation, TLS configuration, application log analysis, and health monitoring using Python.
