from fastapi import FastAPI
from fastapi.responses import Response
from prometheus_client import Counter, generate_latest

import psutil
import os

from ai_agent import generate_recommendations
from remediation_agent import generate_remediation

app = FastAPI(
    title="AI SRE Agent",
    description="AI-powered DevOps/SRE Monitoring Agent",
    version="1.0.0"
)

# Prometheus Counter
REQUEST_COUNT = Counter(
    "api_requests_total",
    "Total API Requests"
)


@app.get("/")
def home():

    REQUEST_COUNT.inc()

    return {
        "message": "AI SRE Agent is running successfully"
    }


@app.get("/health")
def health():

    REQUEST_COUNT.inc()

    return {
        "status": "healthy"
    }


@app.get("/metrics")
def metrics():

    REQUEST_COUNT.inc()

    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent
    disk = psutil.disk_usage('/').percent

    incident = "No Issues"

    if cpu > 80:
        incident = "High CPU Usage"

    elif memory > 80:
        incident = "High Memory Usage"

    elif disk > 90:
        incident = "Disk Almost Full"

    return {
        "cpu_usage": cpu,
        "memory_usage": memory,
        "disk_usage": disk,
        "incident": incident,
        "pod_status": "Running"
    }


@app.get("/analyze-logs")
def analyze_logs():

    REQUEST_COUNT.inc()

    log_file = "logs/sample.log"

    if not os.path.exists(log_file):
        return {
            "error": "Log file not found"
        }

    with open(log_file, "r") as file:
        logs = file.read()

    analysis = []

    if "OOMKilled" in logs:
        analysis.append({
            "issue": "Memory Exhaustion",
            "root_cause": "Application exceeded memory limit",
            "recommendation": "Increase memory allocation"
        })

    if "CrashLoopBackOff" in logs:
        analysis.append({
            "issue": "Pod Crash",
            "root_cause": "Application repeatedly failing during startup",
            "recommendation": "Inspect startup logs and configuration"
        })

    if "Database Connection Failed" in logs:
        analysis.append({
            "issue": "Database Connectivity",
            "root_cause": "Database unavailable or network issue",
            "recommendation": "Verify database service and credentials"
        })

    return {
        "analysis": analysis,
        "total_issues": len(analysis)
    }


@app.get("/incident-report")
def incident_report():

    REQUEST_COUNT.inc()

    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent
    disk = psutil.disk_usage('/').percent

    severity = "LOW"

    if cpu > 80 or memory > 80:
        severity = "HIGH"

    elif cpu > 60 or memory > 60:
        severity = "MEDIUM"

    log_file = "logs/sample.log"

    with open(log_file, "r") as file:
        logs = file.read()

    issues = []

    if "OOMKilled" in logs:
        issues.append("Memory Exhaustion")

    if "CrashLoopBackOff" in logs:
        issues.append("Pod Crash")

    if "Database Connection Failed" in logs:
        issues.append("Database Connectivity")

    return {
        "severity": severity,
        "cpu_usage": cpu,
        "memory_usage": memory,
        "disk_usage": disk,
        "issues_detected": issues,
        "total_issues": len(issues),
        "status": "Incident Report Generated"
    }


@app.get("/ai-analysis")
def ai_analysis():

    REQUEST_COUNT.inc()

    log_file = "logs/sample.log"

    with open(log_file, "r") as file:
        logs = file.read()

    issues = []

    if "OOMKilled" in logs:
        issues.append("Memory Exhaustion")

    if "CrashLoopBackOff" in logs:
        issues.append("Pod Crash")

    if "Database Connection Failed" in logs:
        issues.append("Database Connectivity")

    recommendations = generate_recommendations(issues)

    return {
        "issues": issues,
        "recommendations": recommendations
    }


@app.get("/auto-remediation")
def auto_remediation():

    REQUEST_COUNT.inc()

    log_file = "logs/sample.log"

    with open(log_file, "r") as file:
        logs = file.read()

    issues = []

    if "OOMKilled" in logs:
        issues.append("Memory Exhaustion")

    if "CrashLoopBackOff" in logs:
        issues.append("Pod Crash")

    if "Database Connection Failed" in logs:
        issues.append("Database Connectivity")

    remediation = generate_remediation(issues)

    return {
        "issues": issues,
        "remediation_plan": remediation
    }


@app.get("/prometheus-metrics")
def prometheus_metrics():

    return Response(
        generate_latest(),
        media_type="text/plain"
    )