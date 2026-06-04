# AI SRE Agent

An AI-powered Site Reliability Engineering (SRE) platform built using FastAPI, Docker, Kubernetes, Prometheus, and Grafana for real-time monitoring, incident analysis, alerting, and automated remediation workflows.

---

## Overview

AI SRE Agent is a production-inspired reliability engineering platform that helps monitor application health, analyze incidents, collect system metrics, visualize infrastructure performance, and provide automated remediation recommendations.

The project demonstrates modern DevOps and SRE practices including:

* Containerization with Docker
* Kubernetes Deployment
* Horizontal Pod Autoscaling (HPA)
* Prometheus Monitoring
* Grafana Dashboards
* Grafana Alerting
* Incident Detection & Analysis
* REST APIs using FastAPI

---

## Features

### Monitoring & Observability

* Real-time application monitoring
* Prometheus metrics collection
* CPU and memory utilization tracking
* API request monitoring
* Open file descriptor monitoring

### Incident Management

* Incident reporting API
* Log analysis engine
* Root cause analysis support
* Automated remediation recommendations

### DevOps & Infrastructure

* Dockerized deployment
* Kubernetes deployment
* Kubernetes Service exposure
* Horizontal Pod Autoscaling (HPA)
* Resource requests and limits
* Production-style deployment workflow

### Alerting

* Grafana Alert Rules
* High CPU Usage alerts
* Email notification support
* Real-time monitoring dashboards

---

#  Architecture

```text
                    User
                     │
                     ▼
            FastAPI AI SRE Agent
                     │
      ┌──────────────┼──────────────┐
      ▼              ▼              ▼
 Incident      Log Analysis    Auto Remediation
 Detection

                     │
                     ▼
                Prometheus
                     │
                     ▼
                  Grafana
                     │
                     ▼
               Email Alerts

                     │
                     ▼
            Kubernetes Cluster
             ├── Pod 1
             ├── Pod 2
             └── HPA
```

---

##  Project Structure

```text
ai-sre-agent/
│
├── backend/
│   ├── app.py
│   ├── api/
│   ├── monitoring/
│   └── services/
│
├── frontend/
│
├── docker/
│   └── prometheus.yml
│
├── kubernetes/
│   ├── deployment.yaml
│   └── service.yaml
│
├── screenshots/
│   ├── architecture.png
│   ├── grafana-dashboard.png
│   ├── grafana-alert.png
│   ├── kubernetes-pods.png
│   ├── hpa-autoscaling.png
│   └── swagger-ui.png
│
├── requirements.txt
└── README.md
```

---

## 🛠️ Tech Stack

| Category          | Technologies              |
| ----------------- | ------------------------- |
| Backend           | FastAPI, Python           |
| Monitoring        | Prometheus                |
| Visualization     | Grafana                   |
| Containerization  | Docker                    |
| Orchestration     | Kubernetes                |
| Scaling           | Horizontal Pod Autoscaler |
| API Documentation | Swagger UI                |
| Infrastructure    | Docker Desktop Kubernetes |

---

# Getting Started

## Clone Repository

```bash
git clone <repository-url>
cd ai-sre-agent
```

---

## Create Virtual Environment

```bash
python -m venv .venv
```

Activate:

### Windows

```powershell
.venv\Scripts\activate
```

### Linux / Mac

```bash
source .venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run FastAPI

```bash
cd backend
uvicorn app:app --reload
```

Application:

```text
http://localhost:8000
```

Swagger Docs:

```text
http://localhost:8000/docs
```

---

# Docker Deployment

Build Image:

```bash
docker build -t ai-sre-agent .
```

Run Container:

```bash
docker run -d -p 8000:8000 ai-sre-agent
```

Verify:

```bash
docker ps
```

---

# Kubernetes Deployment

Apply Deployment:

```bash
kubectl apply -f kubernetes/deployment.yaml
```

Apply Service:

```bash
kubectl apply -f kubernetes/service.yaml
```

Verify Pods:

```bash
kubectl get pods
```

Verify Services:

```bash
kubectl get svc
```

---

# Horizontal Pod Autoscaler (HPA)

Create HPA:

```bash
kubectl autoscale deployment ai-sre-agent \
--cpu-percent=50 \
--min=2 \
--max=5
```

Verify:

```bash
kubectl get hpa
```

Example:

```text
NAME           REFERENCE                 TARGETS
ai-sre-agent   Deployment/ai-sre-agent   cpu: 3%/50%
```

---

# Monitoring with Prometheus

Run Prometheus:

```bash
docker run -d \
--name prometheus \
-p 9090:9090 \
-v prometheus.yml:/etc/prometheus/prometheus.yml \
prom/prometheus
```

Prometheus UI:

```text
http://localhost:9090
```

---

# Grafana Dashboard

Grafana URL:

```text
http://localhost:3000
```

Configured Panels:

* Total API Requests
* CPU Usage
* Memory Usage
* Open File Descriptors
* Application Health Metrics

---

# Grafana Alerting

Configured Alert:

### High CPU Usage

Condition:

```text
WHEN CPU > 100
```

Features:

* Email Notifications
* Alert Evaluation Groups
* Alert Status Tracking
* Real-time Alert Management

---

# 🔌 API Endpoints

| Endpoint            | Method | Description             |
| ------------------- | ------ | ----------------------- |
| `/`                 | GET    | Home Endpoint           |
| `/health`           | GET    | Application Health      |
| `/metrics`          | GET    | Prometheus Metrics      |
| `/analyze-logs`     | POST   | Log Analysis            |
| `/incident-report`  | POST   | Incident Reporting      |
| `/ai-analysis`      | POST   | AI Analysis             |
| `/auto-remediation` | POST   | Remediation Suggestions |

---

# 📷 Screenshots

## Architecture Diagram

![Architecture](screenshots/architecture.png)

## Grafana Dashboard

![Dashboard](screenshots/grafana-dashboard.png)

## Grafana Alert

![Alert](screenshots/grafana-alert.png)

## Swagger Documentation

![Swagger](screenshots/swagger-ui.png)

## Kubernetes Pods

![Pods](screenshots/kubernetes-pods.png)

## HPA

![HPA](screenshots/hpa-autoscaling.png)

---

# Key Achievements

* Designed and deployed a complete SRE monitoring platform.
* Implemented Kubernetes-based deployment and scaling.
* Integrated Prometheus and Grafana for observability.
* Configured Grafana alerting with email notifications.
* Built REST APIs for incident detection and remediation.
* Implemented Horizontal Pod Autoscaling based on CPU utilization.

---

# Future Enhancements

* LLM-powered incident analysis
* OpenAI / Ollama integration
* Slack notifications
* Automated remediation execution
* CI/CD with GitHub Actions
* Helm Charts
* Cloud deployment (AWS EKS / GKE / AKS)

---

# Author

**Pragati Rathore**

Mechanical Engineering, IIT Roorkee

Interested in:

* Software Development
* DevOps
* Site Reliability Engineering
* Data Analytics
* Machine Learning

---

# If you found this project useful, please give it a star!
