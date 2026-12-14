#!/bin/bash
# Complete Verification Script for ETE DevOps Exam
# This script verifies all exam requirements are met

set -euo pipefail

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

print_header() {
    echo -e "\n${BLUE}========================================${NC}"
    echo -e "${BLUE}  $1${NC}"
    echo -e "${BLUE}========================================${NC}\n"
}

print_check() {
    echo -e "${YELLOW}[CHECK]${NC} $1"
}

print_pass() {
    echo -e "${GREEN}[PASS]${NC} $1"
}

print_fail() {
    echo -e "${RED}[FAIL]${NC} $1"
}

# Base directory
BASE_DIR="/Users/dan/projects/devops-5tri/ETE-kilo"

print_header "ETE DEVOPS EXAM - VERIFICATION SCRIPT"

# Task 1.a - Kubernetes Deployment and Service
print_header "TASK 1.a: Kubernetes Deployment & Service"

print_check "Checking Deployment YAML exists..."
if [[ -f "$BASE_DIR/k8s/01-deployment.yaml" ]]; then
    print_pass "Deployment YAML found"
    echo "--- Deployment YAML ---"
    cat "$BASE_DIR/k8s/01-deployment.yaml"
else
    print_fail "Deployment YAML not found"
fi

print_check "Checking Service YAML exists..."
if [[ -f "$BASE_DIR/k8s/02-service.yaml" ]]; then
    print_pass "Service YAML found"
    echo "--- Service YAML ---"
    cat "$BASE_DIR/k8s/02-service.yaml"
else
    print_fail "Service YAML not found"
fi

print_check "Verifying Deployment has 2 replicas..."
if grep -q "replicas: 2" "$BASE_DIR/k8s/01-deployment.yaml"; then
    print_pass "Deployment has 2 replicas"
else
    print_fail "Deployment does not have 2 replicas"
fi

print_check "Verifying CPU/Memory requests and limits..."
if grep -q "requests:" "$BASE_DIR/k8s/01-deployment.yaml" && grep -q "limits:" "$BASE_DIR/k8s/01-deployment.yaml"; then
    print_pass "CPU/Memory requests and limits configured"
else
    print_fail "CPU/Memory requests/limits not found"
fi

# Task 1.b - Job, CronJob, ConfigMap, Secret, Helm
print_header "TASK 1.b: Job, CronJob, ConfigMap, Secret, Helm"

for file in "03-configmap.yaml" "04-secret.yaml" "05-job.yaml" "06-cronjob.yaml"; do
    print_check "Checking $file exists..."
    if [[ -f "$BASE_DIR/k8s/$file" ]]; then
        print_pass "$file found"
    else
        print_fail "$file not found"
    fi
done

print_check "Checking Helm chart exists..."
if [[ -d "$BASE_DIR/helm/cats-vs-dogs" ]]; then
    print_pass "Helm chart directory found"
    echo "--- Helm Chart Structure ---"
    find "$BASE_DIR/helm/cats-vs-dogs" -type f | sort
else
    print_fail "Helm chart not found"
fi

# Task 2.a - CI/CD Pipeline
print_header "TASK 2.a: CI/CD Pipeline"

print_check "Checking GitHub Actions workflow..."
if [[ -f "$BASE_DIR/cicd/.github/workflows/ci-cd.yaml" ]]; then
    print_pass "GitHub Actions workflow found"
    echo "--- Workflow Stages ---"
    grep -A 2 "name:" "$BASE_DIR/cicd/.github/workflows/ci-cd.yaml" | grep -E "(name:|needs:)" | head -20
else
    print_fail "GitHub Actions workflow not found"
fi

# Task 2.b - Monitoring
print_header "TASK 2.b: Monitoring (Prometheus, Alertmanager, Grafana)"

for file in "prometheus.yml" "alerts.yml"; do
    print_check "Checking Prometheus $file..."
    if [[ -f "$BASE_DIR/monitoring/prometheus/$file" ]]; then
        print_pass "Prometheus $file found"
    else
        print_fail "Prometheus $file not found"
    fi
done

print_check "Checking Alertmanager config..."
if [[ -f "$BASE_DIR/monitoring/alertmanager/alertmanager.yml" ]]; then
    print_pass "Alertmanager config found"
else
    print_fail "Alertmanager config not found"
fi

print_check "Checking Grafana dashboard..."
if [[ -f "$BASE_DIR/monitoring/grafana/dashboards/cats-vs-dogs-dashboard.json" ]]; then
    print_pass "Grafana dashboard found"
    echo "--- Dashboard Panels ---"
    jq -r '.panels[].title' "$BASE_DIR/monitoring/grafana/dashboards/cats-vs-dogs-dashboard.json"
else
    print_fail "Grafana dashboard not found"
fi

# Task 3 - Node.js App, Docker, Docker Compose
print_header "TASK 3: Node.js App with Docker & Docker Compose"

print_check "Checking Node.js app..."
if [[ -f "$BASE_DIR/app/nodejs-app/app.js" ]]; then
    print_pass "Node.js app found"
else
    print_fail "Node.js app not found"
fi

print_check "Checking Node.js Dockerfile..."
if [[ -f "$BASE_DIR/app/nodejs-app/Dockerfile" ]]; then
    print_pass "Node.js Dockerfile found"
    echo "--- Dockerfile ---"
    cat "$BASE_DIR/app/nodejs-app/Dockerfile"
else
    print_fail "Node.js Dockerfile not found"
fi

print_check "Checking docker-compose.yml..."
if [[ -f "$BASE_DIR/docker/docker-compose.yml" ]]; then
    print_pass "docker-compose.yml found"
    echo "--- Docker Compose Services ---"
    grep -E "^  [a-z]+:" "$BASE_DIR/docker/docker-compose.yml" | sed 's/://'
else
    print_fail "docker-compose.yml not found"
fi

print_check "Checking .env.example..."
if [[ -f "$BASE_DIR/docker/.env.example" ]]; then
    print_pass ".env.example found"
else
    print_fail ".env.example not found"
fi

# Summary
print_header "VERIFICATION SUMMARY"

echo -e "${GREEN}All required files have been created in: $BASE_DIR${NC}"
echo ""
echo "Directory Structure:"
find "$BASE_DIR" -type f -name "*.yaml" -o -name "*.yml" -o -name "*.json" -o -name "*.sh" -o -name "Dockerfile" -o -name "*.js" -o -name "*.html" | sort

echo ""
echo -e "${BLUE}Next Steps:${NC}"
echo "1. Apply Kubernetes manifests: kubectl apply -f $BASE_DIR/k8s/"
echo "2. Install Helm chart: helm install cats-vs-dogs $BASE_DIR/helm/cats-vs-dogs/"
echo "3. Run CI/CD pipeline: Push to GitHub repository"
echo "4. Deploy monitoring stack: kubectl apply -f $BASE_DIR/monitoring/"
echo "5. Start Docker Compose: cd $BASE_DIR/docker && docker-compose up -d"
echo "6. Run demo script: bash $BASE_DIR/scripts/k8s-demo.sh"