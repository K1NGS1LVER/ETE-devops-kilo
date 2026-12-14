# Rolling Update Demonstration

This document describes the rolling update process for the Cats vs Dogs application.

## Current Deployment Configuration

The deployment is configured with a RollingUpdate strategy:
- **maxSurge**: 1 (allows 1 additional pod during update)
- **maxUnavailable**: 0 (ensures no downtime during update)

## Rolling Update Process

### 1. Update Image Version
```bash
# Update to new image version
kubectl set image deployment/cats-vs-dogs -n default \
  cats-vs-dogs=ghcr.io/dan/cats-vs-dogs:v2.0.0

# Or using kubectl patch
kubectl patch deployment cats-vs-dogs -n default -p \
  '{"spec":{"template":{"spec":{"containers":[{"name":"cats-vs-dogs","image":"ghcr.io/dan/cats-vs-dogs:v2.0.0"}]}}}}'
```

### 2. Monitor Rollout Status
```bash
# Watch rollout progress
kubectl rollout status deployment/cats-vs-dogs -n default --timeout=180s

# Check rollout history
kubectl rollout history deployment/cats-vs-dogs -n default

# Check current replica set status
kubectl get rs -n default -l app=cats-vs-dogs
```

### 3. Verify Rolling Update
```bash
# Check pods are updated
kubectl get pods -n default -l app=cats-vs-dogs -o wide

# Verify new version is running
kubectl exec -n default deployment/cats-vs-dogs -- \
  curl -s localhost:8080/api/info | jq .version

# Check service endpoints
kubectl get endpoints cats-vs-dogs -n default
```

### 4. Rollback if Needed
```bash
# Rollback to previous version
kubectl rollout undo deployment/cats-vs-dogs -n default

# Rollback to specific revision
kubectl rollout undo deployment/cats-vs-dogs -n default --to-revision=1

# Verify rollback
kubectl rollout status deployment/cats-vs-dogs -n default
kubectl rollout history deployment/cats-vs-dogs -n default
```

## Expected Output During Rolling Update

### Before Update:
```
NAME                       READY   UP-TO-DATE   AVAILABLE   AGE
cats-vs-dogs               2/2     2            2           5m
```

### During Update:
```
NAME                       READY   UP-TO-DATE   AVAILABLE   AGE
cats-vs-dogs               3/3     3            3           5m
```
(Note: maxSurge=1 allows 3 pods temporarily)

### After Update:
```
NAME                       READY   UP-TO-DATE   AVAILABLE   AGE
cats-vs-dogs               4/4     4            4           6m
```

## Verification Commands

```bash
# Check all pods have new image
kubectl get pods -n default -l app=cats-vs-dogs -o jsonpath='{.items[*].spec.containers[0].image}'

# Verify application responds correctly
kubectl port-forward -n default svc/cats-vs-dogs 8080:80 &
curl http://localhost:8080/api/info
curl http://localhost:8080/api/results

# Check deployment conditions
kubectl describe deployment cats-vs-dogs -n default
```

## Key Points

1. **Zero Downtime**: With `maxUnavailable: 0`, at least the desired number of replicas are always available
2. **Gradual Rollout**: New pods are created before old ones are terminated
3. **Health Checks**: Readiness and liveness probes ensure only healthy pods receive traffic
4. **Revision History**: Up to 5 revisions are kept for rollback capability
5. **Automatic Rollback**: If new pods fail readiness checks, the rollout pauses

## Verification Checklist

- [ ] Deployment shows 4/4 replicas READY and UP-TO-DATE
- [ ] All pods show new image version (v2.0.0)
- [ ] Service endpoints updated with new pod IPs
- [ ] Application responds to /healthz and /readyz
- [ ] API returns correct version (v2.0.0)
- [ ] No errors in pod logs during transition
- [ ] Rollout history shows new revision