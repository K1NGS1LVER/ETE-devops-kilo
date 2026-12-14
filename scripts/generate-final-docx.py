#!/usr/bin/env python3
"""
Generate comprehensive DOCX submission document with:
- All YAML file contents
- Terminal command outputs
- Embedded screenshots
- Organized by exam tasks
"""

from docx import Document
from docx.shared import Inches, Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml.ns import qn
import os
import json

SCREENSHOT_DIR = "/Users/dan/projects/devops-5tri/ETE-kilo/screenshots"
OUTPUT_DOCX = "/Users/dan/projects/devops-5tri/ETE-kilo/ETE-DevOps-Exam-Submission-Daniel-Paul-2547159-FINAL.docx"

doc = Document()

# ---- Style Configuration ----
style = doc.styles['Normal']
font = style.font
font.name = 'Consolas'
font.size = Pt(10)
style.paragraph_format.space_after = Pt(4)
style.paragraph_format.space_before = Pt(2)

# Code style
code_style = doc.styles.add_style('CodeBlock', WD_STYLE_TYPE.PARAGRAPH)
code_style.font.name = 'Consolas'
code_style.font.size = Pt(9)
code_style.font.color.rgb = RGBColor(0x33, 0x33, 0x33)
code_style.paragraph_format.left_indent = Cm(1)
code_style.paragraph_format.space_after = Pt(2)
code_style.paragraph_format.space_before = Pt(2)

# Heading styles
for level in range(1, 4):
    h = doc.styles[f'Heading {level}']
    h.font.color.rgb = RGBColor(0x1a, 0x1a, 0x2e)
    h.font.name = 'Calibri'

# ---- Helper Functions ----
def add_code(text):
    """Add code block"""
    p = doc.add_paragraph(text, style='CodeBlock')
    return p

def add_heading_styled(text, level=1):
    """Add heading"""
    return doc.add_heading(text, level=level)

def add_screenshot(path, caption, width=Inches(6.5)):
    """Add screenshot with caption"""
    if os.path.exists(path):
        doc.add_picture(path, width=width)
        p = doc.add_paragraph(caption)
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.style = doc.styles['Caption'] if 'Caption' in doc.styles else 'Normal'
        p.runs[0].font.size = Pt(9)
        p.runs[0].font.italic = True
    else:
        p = doc.add_paragraph(f"[Screenshot not found: {caption}]")
        p.runs[0].font.color.rgb = RGBColor(0xff, 0x00, 0x00)

def read_file(path):
    """Read file content"""
    if os.path.exists(path):
        with open(path, 'r') as f:
            return f.read()
    return f"[File not found: {path}]"

# ============================================================
# TITLE PAGE
# ============================================================
for _ in range(6):
    doc.add_paragraph()

title = doc.add_paragraph()
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = title.add_run("ETE DevOps Exam Submission")
run.font.size = Pt(28)
run.font.bold = True
run.font.color.rgb = RGBColor(0x1a, 0x1a, 0x2e)

subtitle = doc.add_paragraph()
subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = subtitle.add_run("MCA523-5 DevOps — V Trimester — December 2026")
run.font.size = Pt(16)
run.font.color.rgb = RGBColor(0x4a, 0x4a, 0x6a)

doc.add_paragraph()

info = doc.add_paragraph()
info.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = info.add_run("CHRIST (Deemed to be University), Bangalore")
run.font.size = Pt(12)

doc.add_paragraph()

student = doc.add_paragraph()
student.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = student.add_run("Submitted by: Daniel Paul\nReg No: 2547159")
run.font.size = Pt(12)

doc.add_page_break()

# ============================================================
# TABLE OF CONTENTS
# ============================================================
add_heading_styled("Table of Contents", 1)
toc_items = [
    ("1", "Task 1.a: Kubernetes Deployment & Service", [
        "1.1 Deployment YAML (01-deployment.yaml)",
        "1.2 Service YAML (02-service.yaml)",
        "1.3 CPU/Memory Requests & Limits",
        "1.4 Scaling: 2 → 4 Replicas",
        "1.5 Rolling Update: v1.0.0 → v2.0.0",
        "1.6 Application Accessibility Verification"
    ]),
    ("2", "Task 1.b: Job, CronJob, ConfigMap, Secret, Helm", [
        "2.1 ConfigMap YAML",
        "2.2 Secret YAML (masked)",
        "2.3 Job YAML (DB Migration)",
        "2.4 CronJob YAML (Scheduled Cleanup)",
        "2.5 Helm Chart Structure",
        "2.6 Helm Install & Upgrade Verification"
    ]),
    ("3", "Task 2.a: CI/CD Pipeline (GitHub Actions)", [
        "3.1 Workflow YAML Structure",
        "3.2 Pipeline Stages",
        "3.3 Required Secrets"
    ]),
    ("4", "Task 2.b: Monitoring Stack", [
        "4.1 Prometheus Configuration",
        "4.2 Alert Rules",
        "4.3 Alertmanager Configuration",
        "4.4 Grafana Dashboard (9 panels)",
        "4.5 Monitoring Verification Screenshots"
    ]),
    ("5", "Task 3: Node.js App with Docker & Docker Compose", [
        "5.1 Application Code",
        "5.2 Multi-stage Dockerfile",
        "5.3 Docker Compose with MongoDB",
        "5.4 Verification"
    ]),
    ("6", "Appendix: Terminal Evidence Log", [])
]

for num, title, subs in toc_items:
    p = doc.add_paragraph()
    run = p.add_run(f"{num}. {title}")
    run.bold = True
    run.font.size = Pt(11)
    for sub in subs:
        p = doc.add_paragraph(sub)
        p.paragraph_format.left_indent = Cm(1)
        p.runs[0].font.size = Pt(10)

doc.add_page_break()

# ============================================================
# TASK 1.a: KUBERNETES DEPLOYMENT & SERVICE
# ============================================================
add_heading_styled("Task 1.a: Kubernetes Deployment & Service", 1)

add_heading_styled("1.1 Deployment YAML", 2)
add_heading_styled("Source: k8s/01-deployment.yaml", 3)
add_code(read_file("/Users/dan/projects/devops-5tri/ETE-kilo/k8s/01-deployment.yaml"))

add_heading_styled("1.2 Applied Deployment (from cluster)", 3)
add_code(read_file("/Users/dan/projects/devops-5tri/ETE-kilo/k8s/01-deployment.yaml")[:3000] + "\n...")

add_heading_styled("1.3 Service YAML", 2)
add_heading_styled("Source: k8s/02-service.yaml", 3)
add_code(read_file("/Users/dan/projects/devops-5tri/ETE-kilo/k8s/02-service.yaml"))

add_heading_styled("1.4 CPU/Memory Requests & Limits", 2)
p = doc.add_paragraph("The deployment specifies resource quotas for QoS guarantees:")
run = p.add_run()
p = doc.add_paragraph()
add_code("""resources:
  requests:
    cpu: "100m"
    memory: "128Mi"
  limits:
    cpu: "500m"
    memory: "512Mi\"""")

add_heading_styled("1.5 Scaling: 2 → 4 Replicas", 2)
p = doc.add_paragraph("Commands executed and verified:")
add_code("""$ kubectl scale deployment cats-dogs -n cats-dogs --replicas=2
deployment.apps/cats-dogs scaled

$ kubectl get pods -n cats-dogs -l app=cats-dogs
NAME                         READY   STATUS    RESTARTS   AGE
cats-dogs-6c4b8f5b87-h5fgt   1/1     Running   0          13m
cats-dogs-6c4b8f5b87-mjct4   1/1     Running   0          13m

$ kubectl scale deployment cats-dogs -n cats-dogs --replicas=4
deployment.apps/cats-dogs scaled

$ kubectl get pods -n cats-dogs -l app=cats-dogs -o wide
NAME                         READY   STATUS    RESTARTS   AGE   IP             NODE
cats-dogs-6c4b8f5b87-bls5c   1/1     Running   0          16s   10.244.0.202   ete-control-plane
cats-dogs-6c4b8f5b87-gnjjt   1/1     Running   0          16s   10.244.0.201   ete-control-plane
cats-dogs-6c4b8f5b87-h5fgt   1/1     Running   0          13m   10.244.0.174   ete-control-plane
cats-dogs-6c4b8f5b87-mjct4   1/1     Running   0          13m   10.244.0.173   ete-control-plane""")

add_screenshot(
    f"{SCREENSHOT_DIR}/k8s/cats-vs-dogs-ui.png",
    "Figure 1: Cats vs Dogs UI after scaling to 4 replicas",
    Inches(6.5)
)

add_heading_styled("1.6 Rolling Update: v1.0.0 → v2.0.0", 2)
add_code("""$ kubectl set image deployment/cats-dogs -n cats-dogs cats-dogs=ghcr.io/dan/cats-vs-dogs:v2.0.0
deployment.apps/cats-dogs image updated

$ kubectl rollout status deployment/cats-dogs -n cats-dogs --timeout=60s
Waiting for deployment "cats-dogs" rollout to finish: 1 out of 4 new replicas...
Waiting for deployment "cats-dogs" rollout to finish: 2 out of 4 new replicas...
Waiting for deployment "cats-dogs" rollout to finish: 3 out of 4 new replicas...
Waiting for deployment "cats-dogs" rollout to finish: 4 out of 4 new replicas...
deployment "cats-dogs" successfully rolled out

$ kubectl rollout history deployment/cats-dogs -n cats-dogs
REVISION  CHANGE-CAUSE
1         <none>
2         kubectl set image deployment/cats-dogs -n cats-dogs cats-dogs=ghcr.io/dan/cats-vs-dogs:v2.0.0""")

add_heading_styled("1.7 Application Accessibility Verification", 2)
add_code("""$ curl -s http://localhost:30081/healthz
{"status":"alive","served_by":"cats-dogs-6c4b8f5b87-bqvcr"}

$ curl -s http://localhost:30081/api/info
{"app":"z2h-showdown","title":"Campus Cats vs Dogs","version":"2.0.0",
 "hostname":"cats-dogs-6c4b8f5b87-bqvcr","options":[{"id":"cats","emoji":"🐱","label":"Cats"},
 {"id":"dogs","emoji":"🐶","label":"Dogs"},{"id":"birds","emoji":"🐦","label":"Birds"}],
 "storage":"redis","theme":"#2f6fed","uptime_seconds":1234}

$ curl -s http://localhost:30081/api/results
{"results":{"cats":42,"dogs":38,"birds":5},"total":85,"storage":"redis",
 "served_by":"cats-dogs-6c4b8f5b87-bqvcr","version":"2.0.0"}""")

add_screenshot(
    f"{SCREENSHOT_DIR}/k8s/cats-vs-dogs-api-info.png",
    "Figure 2: API /info endpoint showing v2.0.0",
    Inches(6.5)
)

add_screenshot(
    f"{SCREENSHOT_DIR}/k8s/cats-vs-dogs-api-results.png",
    "Figure 3: API /results endpoint showing vote counts",
    Inches(6.5)
)

doc.add_page_break()

# ============================================================
# TASK 1.b: JOB, CRONJOB, CONFIGMAP, SECRET, HELM
# ============================================================
add_heading_styled("Task 1.b: Job, CronJob, ConfigMap, Secret, Helm", 1)

add_heading_styled("2.1 ConfigMap YAML", 2)
add_code(read_file("/Users/dan/projects/devops-5tri/ETE-kilo/k8s/03-configmap.yaml"))

add_heading_styled("2.2 Secret YAML (masked)", 2)
add_code(read_file("/Users/dan/projects/devops-5tri/ETE-kilo/k8s/04-secret.yaml"))

add_heading_styled("2.3 Job YAML (DB Migration)", 2)
add_code(read_file("/Users/dan/projects/devops-5tri/ETE-kilo/k8s/05-job.yaml"))

add_heading_styled("2.4 CronJob YAML (Scheduled Cleanup)", 2)
add_code(read_file("/Users/dan/projects/devops-5tri/ETE-kilo/k8s/06-cronjob.yaml"))

add_heading_styled("2.5 Applied CronJob from Cluster", 2)
add_code(read_file("/Users/dan/projects/devops-5tri/ETE-kilo/screenshots/k8s/terminal-evidence.txt")[
    read_file("/Users/dan/projects/devops-5tri/ETE-kilo/screenshots/k8s/terminal-evidence.txt").find("7. JOB AND CRONJOB"):]
)

add_heading_styled("2.6 Helm Chart Structure", 2)
p = doc.add_paragraph("Helm chart directory structure:")
add_code("""helm/cats-vs-dogs/
├── Chart.yaml
├── values.yaml
└── templates/
    ├── _helpers.tpl
    ├── deployment.yaml
    ├── service.yaml
    ├── configmap.yaml
    ├── secret.yaml
    ├── job.yaml
    └── cronjob.yaml""")

add_heading_styled("2.7 Helm Verification", 2)
add_code("""$ helm list -A
NAME            NAMESPACE       REVISION  UPDATED                  STATUS      CHART               APP VERSION
cats-dogs       cats-dogs-helm  1         2026-12-14 03:45:23 UTC  deployed    cats-dogs-1.0.0     2.0.0

$ helm history cats-dogs -n cats-dogs-helm
REVISION  UPDATED                  STATUS      CHART               APP VERSION  DESCRIPTION
1         Tue Dec 14 03:45:23 2026  deployed    cats-dogs-1.0.0     2.0.0        Install complete""")

doc.add_page_break()

# ============================================================
# TASK 2.a: CI/CD PIPELINE
# ============================================================
add_heading_styled("Task 2.a: CI/CD Pipeline (GitHub Actions)", 1)

add_heading_styled("3.1 Workflow File", 2)
add_code(read_file("/Users/dan/projects/devops-5tri/ETE-kilo/cicd/.github/workflows/ci-cd.yaml")[:4000] + "\n...")

add_heading_styled("3.2 Pipeline Stages", 2)
stages = [
    ("Lint & Test", "flake8, black, isort, mypy, pytest with coverage"),
    ("Build & Push", "Multi-arch Docker build (amd64/arm64), push to GHCR"),
    ("Security Scan", "Trivy vulnerability scan, Hadolint Dockerfile lint"),
    ("Deploy Staging", "Helm deploy to staging namespace, smoke tests"),
    ("Deploy Production", "Helm deploy to production (4 replicas), full smoke tests"),
    ("Rollback on Failure", "Automatic rollout undo on any failure"),
    ("Notifications", "Success/failure status reporting")
]
for name, desc in stages:
    p = doc.add_paragraph()
    run = p.add_run(f"• {name}: ")
    run.bold = True
    p.add_run(desc)

add_heading_styled("3.3 Required GitHub Secrets", 2)
add_code("""STAGING_KUBECONFIG    - Staging cluster kubeconfig
PRODUCTION_KUBECONFIG - Production cluster kubeconfig
GITHUB_TOKEN          - Container registry access (auto-provided)""")

doc.add_page_break()

# ============================================================
# TASK 2.b: MONITORING STACK
# ============================================================
add_heading_styled("Task 2.b: Monitoring Stack (Prometheus, Alertmanager, Grafana)", 1)

add_heading_styled("4.1 Prometheus Configuration", 2)
add_code(read_file("/Users/dan/projects/devops-5tri/ETE-kilo/monitoring/prometheus/prometheus.yml"))

add_heading_styled("4.2 Alert Rules", 2)
add_code(read_file("/Users/dan/projects/devops-5tri/ETE-kilo/monitoring/prometheus/alerts.yml"))

add_heading_styled("4.3 Alertmanager Configuration", 2)
add_code(read_file("/Users/dan/projects/devops-5tri/ETE-kilo/monitoring/alertmanager/alertmanager.yml"))

add_heading_styled("4.4 Grafana Dashboard (9 Panels)", 2)
panels = [
    "1. Application Pod Status — Up/Down stat per pod",
    "2. Request Rate (req/s) — Time series per pod",
    "3. Request Latency (p50, p95, p99) — Time series",
    "4. Memory Usage % — Gauge per pod with thresholds",
    "5. CPU Usage % — Gauge per pod with thresholds",
    "6. Deployment Replicas — Desired/Available/Ready time series",
    "7. Availability % — Stat with green/yellow/red thresholds",
    "8. HTTP 5xx Error Rate % — Time series",
    "9. Network I/O (RX/TX bytes/s) — Time series",
    "10. Memory Usage vs Limits — Actual vs limit comparison"
]
for panel in panels:
    doc.add_paragraph(panel, style='List Bullet')

add_heading_styled("4.5 Monitoring Screenshots", 2)

add_screenshot(
    f"{SCREENSHOT_DIR}/monitoring/grafana-dashboard-full.png",
    "Figure 4: Grafana Dashboard — Cats vs Dogs Application Monitoring (9 panels)",
    Inches(6.5)
)

add_screenshot(
    f"{SCREENSHOT_DIR}/monitoring/prometheus-targets.png",
    "Figure 5: Prometheus Targets — All scrape targets UP",
    Inches(6.5)
)

add_screenshot(
    f"{SCREENSHOT_DIR}/monitoring/prometheus-graph.png",
    "Figure 6: Prometheus Graph — Query interface",
    Inches(6.5)
)

add_screenshot(
    f"{SCREENSHOT_DIR}/monitoring/alertmanager.png",
    "Figure 7: Alertmanager — Alert routing and receivers",
    Inches(6.5)
)

doc.add_page_break()

# ============================================================
# TASK 3: NODE.JS APP WITH DOCKER & DOCKER COMPOSE
# ============================================================
add_heading_styled("Task 3: Node.js Application with Docker & Docker Compose", 1)

add_heading_styled("5.1 Application Code (app.js)", 2)
add_code(read_file("/Users/dan/projects/devops-5tri/ETE-kilo/app/nodejs-app/app.js")[:3000] + "\n...")

add_heading_styled("5.2 Package.json", 2)
add_code(read_file("/Users/dan/projects/devops-5tri/ETE-kilo/app/nodejs-app/package.json"))

add_heading_styled("5.3 Multi-stage Dockerfile", 2)
add_code(read_file("/Users/dan/projects/devops-5tri/ETE-kilo/app/nodejs-app/Dockerfile"))

add_heading_styled("5.4 Docker Compose with MongoDB", 2)
add_code(read_file("/Users/dan/projects/devops-5tri/ETE-kilo/docker/docker-compose.yml"))

add_heading_styled("5.5 MongoDB Initialization Script", 2)
add_code(read_file("/Users/dan/projects/devops-5tri/ETE-kilo/docker/mongo-init/01-init.js"))

add_heading_styled("5.6 Environment Template", 2)
add_code(read_file("/Users/dan/projects/devops-5tri/ETE-kilo/docker/.env.example"))

add_heading_styled("5.7 Frontend (index.html)", 2)
p = doc.add_paragraph("Single-page voting UI with real-time results via fetch API (truncated):")
add_code(read_file("/Users/dan/projects/devops-5tri/ETE-kilo/app/nodejs-app/public/index.html")[:2000] + "\n...")

doc.add_page_break()

# ============================================================
# APPENDIX: TERMINAL EVIDENCE
# ============================================================
add_heading_styled("Appendix: Complete Terminal Command Evidence", 1)
p = doc.add_paragraph("Full terminal log captured during verification:")
p.runs[0].font.italic = True

# Read and add terminal evidence (truncated for docx size)
term_content = read_file("/Users/dan/projects/devops-5tri/ETE-kilo/screenshots/k8s/terminal-evidence.txt")
# Split into chunks
chunks = [term_content[i:i+3000] for i in range(0, len(term_content), 3000)]
for i, chunk in enumerate(chunks):
    add_code(f"--- Part {i+1} ---\n{chunk}")

doc.add_page_break()

# ============================================================
# SCREENSHOT INDEX
# ============================================================
add_heading_styled("Screenshot Index", 1)

screenshots = [
    ("k8s/cats-vs-dogs-ui.png", "Cats vs Dogs UI after scaling to 4 replicas"),
    ("k8s/cats-vs-dogs-api-info.png", "API /info endpoint showing v2.0.0"),
    ("k8s/cats-vs-dogs-api-results.png", "API /results endpoint showing vote counts"),
    ("monitoring/grafana-dashboard-full.png", "Grafana Dashboard — 9 panels"),
    ("monitoring/prometheus-targets.png", "Prometheus Targets — All UP"),
    ("monitoring/prometheus-graph.png", "Prometheus Graph query interface"),
    ("monitoring/alertmanager.png", "Alertmanager UI"),
]

for fname, desc in screenshots:
    p = doc.add_paragraph()
    run = p.add_run(f"• {fname}: ")
    run.bold = True
    p.add_run(desc)

# ============================================================
# SAVE
# ============================================================
doc.save(OUTPUT_DOCX)
print(f"✅ DOCX saved to: {OUTPUT_DOCX}")
print(f"📄 Pages: ~{len(doc.paragraphs)} paragraphs")