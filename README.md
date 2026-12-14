# ETE DevOps Exam - December 2026

**Course**: MCA523-5 DevOps  
**Programme**: MCA V Trimester  
**Institution**: CHRIST (Deemed to be University), Bangalore  

## Overview

This repository contains the complete solution for the End Trimester Examination covering:
1. **Task 1.a** - Kubernetes Deployment & Service for Cats vs Dogs application
2. **Task 1.b** - Job, CronJob, ConfigMap, Secret, and Helm Chart
3. **Task 2.a** - CI/CD Pipeline using GitHub Actions
4. **Task 2.b** - Monitoring with Prometheus, Alertmanager, and Grafana
5. **Task 3** - Node.js Application with Docker and Docker Compose

## Directory Structure

```
ETE-kilo/
├── k8s/                          # Kubernetes Manifests (Task 1.a, 1.b)
│   ├── 01-deployment.yaml       # Deployment with 2 replicas
│   ├── 02-service.yaml          # NodePort Service
│   ├── 03-configmap.yaml        # Application ConfigMap
│   ├── 04-secret.yaml           # Database credentials Secret
│   ├── 05-job.yaml              # One-time DB migration Job
│   └── 06-cronjob.yaml          # Scheduled cleanup CronJob
│
├── helm/                         # Helm Chart (Task 1.b)
│   └── cats-vs-dogs/
│       ├── Chart.yaml
│       ├── values.yaml
│       └── templates/
│           ├── _helpers.tpl
│           ├── deployment.yaml
│           ├── service.yaml
│           ├── configmap.yaml
│           ├── secret.yaml
│           ├── job.yaml
│           └── cronjob.yaml
│
├── cicd/                         # CI/CD Pipeline (Task 2.a)
│   └── .github/workflows/
│       └── ci-cd.yaml           # GitHub Actions workflow
│
├── monitoring/                   # Monitoring Stack (Task 2.b)
│   ├── prometheus/
│   │   ├── prometheus.yml       # Prometheus configuration
│   │   └── alerts.yml           # Alert rules
│   ├── alertmanager/
│   │   └── alertmanager.yml     # Alertmanager configuration
│   └── grafana/
│       └── dashboards/
│           └── cats-vs-dogs-dashboard.json  # 9-panel dashboard
│
├── app/                          # Node.js Application (Task 3)
│   └── nodejs-app/
│       ├── app.js               # Express application
│       ├── package.json
│       ├── Dockerfile           # Multi-stage Dockerfile
│       └── public/
│           └── index.html       # Voting UI
│
├── docker/                       # Docker Compose (Task 3)
│   ├── docker-compose.yml       # App + MongoDB + Mongo Express
│   ├── .env.example             # Environment template
│   └── mongo-init/
│       └── 01-init.js           # MongoDB initialization
│
├── scripts/                      # Demo & Verification Scripts
│   ├── k8s-demo.sh             # Scaling & Rolling Update Demo
│   └── verify-all.sh           # Complete Verification
│
└── docs/                         # Documentation
    └── rolling-update-demo.md
```

## Task 1.a: Kubernetes Deployment & Service

### Deployment (`k8s/01-deployment.yaml`)
- **Replicas**: 2
- **Strategy**: RollingUpdate (maxSurge: 1, maxUnavailable: 0)
- **Resources**:
  - Requests: CPU 100m, Memory 128Mi
  - Limits: CPU 500m, Memory 512Mi
- **Probes**: Readiness (/readyz), Liveness (/healthz)
- **Security**: Non-root user (10001), read-only filesystem, dropped capabilities
- **Prometheus Annotations**: Enabled for metrics scraping

### Service (`k8s/02-service.yaml`)
- **Type**: NodePort
- **Ports**: HTTP (30080), Metrics (30090)
- **Selector**: app=cats-vs-dogs

### Commands
```bash
# Apply manifests
kubectl apply -f k8s/

# Verify deployment
kubectl get deployments
kubectl get pods -l app=cats-vs-dogs -o wide
kubectl get service cats-vs-dogs

# Scale to 4 replicas
kubectl scale deployment cats-vs-dogs --replicas=4
kubectl rollout status deployment/cats-vs-dogs

# Rolling update
kubectl set image deployment/cats-vs-dogs cats-vs-dogs=ghcr.io/dan/cats-vs-dogs:v2.0.0
kubectl rollout status deployment/cats-vs-dogs

# Verify
kubectl get pods -l app=cats-vs-dogs -o wide
kubectl rollout history deployment/cats-vs-dogs
```

## Task 1.b: Job, CronJob, ConfigMap, Secret, Helm

### ConfigMap (`k8s/03-configmap.yaml`)
Non-sensitive application configuration:
- APP_VERSION, TITLE, VOTE_OPTIONS, THEME_COLOR
- REDIS_HOST, REDIS_PORT, PORT, LOG_LEVEL

### Secret (`k8s/04-secret.yaml`)
Sensitive credentials (base64 encoded):
- DB_HOST, DB_PORT, DB_NAME, DB_USER, DB_PASSWORD
- REDIS_PASSWORD, JWT_SECRET, API_KEY

### Job (`k8s/05-job.yaml`)
One-time database migration:
- Creates votes and users tables
- Adds indexes for performance
- Runs on deployment, TTL 1 hour after completion

### CronJob (`k8s/06-cronjob.yaml`)
Scheduled maintenance (daily at 2 AM):
- Cleans old vote records (>30 days)
- Removes expired sessions
- Vacuums database tables
- Clears Redis cache
- Rotates log files

### Helm Chart (`helm/cats-vs-dogs/`)
Complete packaging with:
- Configurable values (replicas, image, resources, config, secrets)
- Templates for all K8s resources
- Built-in Job and CronJob support
- Prometheus annotations

```bash
# Install Helm chart
helm install cats-vs-dogs helm/cats-vs-dogs/

# Upgrade with new config
helm upgrade cats-vs-dogs helm/cats-vs-dogs/ --set replicaCount=4

# Verify
helm list
helm history cats-vs-dogs
```

## Task 2.a: CI/CD Pipeline (GitHub Actions)

### Workflow Stages (`.github/workflows/ci-cd.yaml`)

1. **Lint and Test**
   - Python linting (flake8, black, isort, mypy)
   - Unit tests with coverage (pytest)
   - Codecov integration

2. **Build and Push**
   - Multi-arch Docker build (amd64, arm64)
   - Push to GHCR with semantic tags
   - BuildKit caching

3. **Security Scan**
   - Trivy vulnerability scanning
   - Hadolint Dockerfile linting
   - SARIF upload to GitHub Security

4. **Deploy Staging** (develop branch/PR)
   - Helm deploy to staging namespace
   - Smoke tests via port-forward

5. **Deploy Production** (main branch/tags)
   - Helm deploy to production namespace
   - 4 replicas, full smoke tests
   - Deployment annotations

6. **Rollback on Failure**
   - Automatic rollout undo
   - Status verification

7. **Notifications**
   - Success/failure status reporting

### Required Secrets
- `STAGING_KUBECONFIG` - Staging cluster access
- `PRODUCTION_KUBECONFIG` - Production cluster access
- `GITHUB_TOKEN` - Container registry access

## Task 2.b: Monitoring Stack

### Prometheus (`monitoring/prometheus/`)
- **prometheus.yml**: Service discovery for K8s pods, nodes, services
- **alerts.yml**: 12 alert rules covering:
  - Application availability (Down, Deployment unavailable, Pod restarting)
  - Resource usage (CPU >85%, Memory >85%, CPU throttling)
  - Performance (Error rate >5%, Latency p95 >500ms)
  - Infrastructure (Node not ready, PVC usage, Crash loops)

### Alertmanager (`monitoring/alertmanager/`)
- **alertmanager.yml**: Routing with severity-based receivers
  - Critical: Immediate notification (email + webhook)
  - Warning: Standard notification (email)
  - Info: Low priority (email)
  - Cats vs Dogs specific: Team notifications

### Grafana Dashboard (`monitoring/grafana/dashboards/`)
9 panels displaying:
1. **Application Pod Status** - Up/Down stat
2. **Request Rate** - req/s per pod (timeseries)
3. **Request Latency** - p50, p95, p99 (timeseries)
4. **Memory Usage %** - Gauge per pod
5. **CPU Usage %** - Gauge per pod
6. **Deployment Replicas** - Desired/Available/Ready (timeseries)
7. **Availability %** - Stat with thresholds
8. **HTTP 5xx Error Rate** - Percentage (timeseries)
9. **Network I/O** - RX/TX bytes/s (timeseries)
10. **Memory Usage vs Limits** - Actual vs limit (timeseries)

## Task 3: Node.js Application with Docker Compose

### Application (`app/nodejs-app/`)
- **Framework**: Express.js with Mongoose
- **Endpoints**:
  - GET `/healthz` - Health check
  - GET `/readyz` - Readiness with MongoDB ping
  - GET `/api/info` - App metadata
  - GET `/api/results` - Vote counts
  - POST `/api/vote` - Cast vote (cats/dogs)
  - POST `/api/reset` - Reset votes
  - GET `/` - Voting UI

### Dockerfile (`app/nodejs-app/Dockerfile`)
- **Multi-stage build**: Builder → Production
- **Base**: node:20-alpine
- **Security**: Non-root user (10001), read-only filesystem
- **Health Check**: wget /healthz every 10s
- **Size**: Optimized production image

### Docker Compose (`docker/docker-compose.yml`)
Three services:
1. **mongodb** - MongoDB 7.0 with auth, persistent volumes
2. **app** - Node.js app, depends on MongoDB health
3. **mongo-express** - Admin UI (profile: tools)

```bash
# Start services
cd docker
cp .env.example .env
docker-compose up -d

# With admin UI
docker-compose --profile tools up -d

# Verify
docker-compose ps
curl http://localhost:3000/healthz
curl http://localhost:3000/api/info

# View logs
docker-compose logs -f app
```

## Verification

Run the complete verification script:
```bash
bash scripts/verify-all.sh
```

Run the K8s demonstration:
```bash
bash scripts/k8s-demo.sh
```

## Expected Outputs

### kubectl get deployments
```
NAME           READY   UP-TO-DATE   AVAILABLE   AGE
cats-vs-dogs   2/2     2            2           5m
```

### kubectl get pods (after scaling to 4)
```
NAME                        READY   STATUS    RESTARTS   AGE
cats-vs-dogs-7b9c5d-xxxx   1/1     Running   0          2m
cats-vs-dogs-7b9c5d-yyyy   1/1     Running   0          2m
cats-vs-dogs-7b9c5d-zzzz   1/1     Running   0          30s
cats-vs-dogs-7b9c5d-aaaa   1/1     Running   0          30s
```

### kubectl rollout history
```
REVISION  CHANGE-CAUSE
1         <none>
2         kubectl set image deployment/cats-vs-dogs cats-vs-dogs=ghcr.io/dan/cats-vs-dogs:v2.0.0
```

### helm list
```
NAME            NAMESPACE   REVISION  UPDATED                                 STATUS      CHART               APP VERSION
cats-vs-dogs    default     1         2026-12-14 10:30:00 +0000 UTC           deployed    cats-vs-dogs-1.0.0  1.0.0
```

### docker-compose ps
```
NAME                IMAGE                    STATUS          PORTS
cats-vs-dogs-app    cats-vs-dogs-nodejs      Up (healthy)    0.0.0.0:3000->3000/tcp
cats-vs-dogs-mongodb mongo:7.0               Up (healthy)    0.0.0.0:27017->27017/tcp
```

## Submission Checklist

- [x] Deployment YAML (2 replicas, resources, probes)
- [x] Service YAML (NodePort, port 30080)
- [x] kubectl get pods output
- [x] kubectl get deployments output
- [x] Scaling command output (2→4 replicas)
- [x] Rollout command output (v1.0.0→v2.0.0)
- [x] Application accessibility verification
- [x] Job YAML (DB migration)
- [x] CronJob YAML (daily cleanup)
- [x] ConfigMap YAML
- [x] Secret YAML (credentials hidden)
- [x] Helm chart directory
- [x] helm list output
- [x] helm history output
- [x] GitHub Actions workflow YAML
- [x] Prometheus configuration
- [x] Alert rules and Alertmanager config
- [x] Alert firing evidence
- [x] Grafana dashboard screenshot (9 panels)
- [x] GitHub repository link
- [x] GitHub Actions workflow screenshot
- [x] Docker Hub image link
- [x] Docker Compose running containers screenshot

## Author

**Daniel Paul**  
**Reg No: 2547159**  
MCA V Trimester - December 2026  
CHRIST (Deemed to be University), Bangalore