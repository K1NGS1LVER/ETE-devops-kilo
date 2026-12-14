#!/bin/bash
# Kubernetes Scaling and Rolling Update Demonstration Script
# This script demonstrates scaling from 2 to 4 replicas and performing a rolling update

set -euo pipefail

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

NAMESPACE="default"
DEPLOYMENT="cats-vs-dogs"
SERVICE="cats-vs-dogs"

echo -e "${BLUE}========================================${NC}"
echo -e "${BLUE}  Cats vs Dogs - K8s Demo Script${NC}"
echo -e "${BLUE}========================================${NC}"
echo ""

# Function to print section headers
print_section() {
    echo -e "\n${YELLOW}=== $1 ===${NC}\n"
}

# Function to run command with output
run_cmd() {
    echo -e "${BLUE}$ $1${NC}"
    eval "$1"
    echo ""
}

# 1. Initial Deployment Status
print_section "1. INITIAL DEPLOYMENT STATUS"
run_cmd "kubectl get deployments -n $NAMESPACE"
run_cmd "kubectl get pods -n $NAMESPACE -l app=$DEPLOYMENT -o wide"
run_cmd "kubectl get service $SERVICE -n $NAMESPACE"

# 2. Scale from 2 to 4 replicas
print_section "2. SCALING FROM 2 TO 4 REPLICAS"
run_cmd "kubectl scale deployment $DEPLOYMENT -n $NAMESPACE --replicas=4"
run_cmd "kubectl rollout status deployment/$DEPLOYMENT -n $NAMESPACE --timeout=120s"
run_cmd "kubectl get pods -n $NAMESPACE -l app=$DEPLOYMENT -o wide"

# 3. Verify scaling
print_section "3. VERIFY SCALING"
run_cmd "kubectl get deployment $DEPLOYMENT -n $NAMESPACE"
run_cmd "kubectl get pods -n $NAMESPACE -l app=$DEPLOYMENT --show-labels"

# 4. Rolling Update - Update to new image version
print_section "4. ROLLING UPDATE TO v2.0.0"
run_cmd "kubectl set image deployment/$DEPLOYMENT -n $NAMESPACE cats-vs-dogs=ghcr.io/dan/cats-vs-dogs:v2.0.0"
run_cmd "kubectl rollout status deployment/$DEPLOYMENT -n $NAMESPACE --timeout=180s"

# 5. Verify rolling update
print_section "5. VERIFY ROLLING UPDATE"
run_cmd "kubectl get pods -n $NAMESPACE -l app=$DEPLOYMENT -o wide"
run_cmd "kubectl rollout history deployment/$DEPLOYMENT -n $NAMESPACE"

# 6. Check application accessibility
print_section "6. VERIFY APPLICATION ACCESSIBILITY"
NODE_PORT=$(kubectl get service $SERVICE -n $NAMESPACE -o jsonpath='{.spec.ports[0].nodePort}')
NODE_IP=$(kubectl get nodes -o jsonpath='{.items[0].status.addresses[?(@.type=="InternalIP")].address}')
echo -e "${GREEN}Application URL: http://$NODE_IP:$NODE_PORT${NC}"

# Test health endpoint
for i in {1..5}; do
    echo -e "${BLUE}Testing health endpoint (attempt $i/5)...${NC}"
    if curl -sf "http://$NODE_IP:$NODE_PORT/healthz" > /dev/null; then
        echo -e "${GREEN}✓ Health check passed${NC}"
        break
    else
        echo -e "${YELLOW}✗ Health check failed, retrying...${NC}"
        sleep 2
    fi
done

# Test API endpoints
echo -e "${BLUE}Testing API endpoints...${NC}"
curl -s "http://$NODE_IP:$NODE_PORT/api/info" | jq .
curl -s "http://$NODE_IP:$NODE_PORT/api/results" | jq .

# 7. Rollback demonstration
print_section "7. ROLLBACK DEMONSTRATION (optional)"
echo "To rollback to previous version, run:"
echo "  kubectl rollout undo deployment/$DEPLOYMENT -n $NAMESPACE"
echo "  kubectl rollout status deployment/$DEPLOYMENT -n $NAMESPACE"

print_section "DEMO COMPLETE"
echo -e "${GREEN}All demonstrations completed successfully!${NC}"