# IA2GOOD Platform - Deployment Guide

## Deployment Options

1. **Docker Compose** (Development/Testing)
2. **Kubernetes** (Production)
3. **AWS ECS** (Alternative Production)

## Docker Compose Deployment

### Development
```bash
docker-compose up -d
```

### Production
```bash
docker-compose -f docker-compose.prod.yml up -d
```

## Kubernetes Deployment

### Prerequisites
- Kubernetes cluster (EKS, GKE, or AKS)
- kubectl configured
- Docker images pushed to registry

### 1. Create Namespaces
```bash
kubectl apply -f infrastructure/kubernetes/namespaces/namespaces.yaml
```

### 2. Create Secrets
```bash
# Create database secret
kubectl create secret generic ia2good-secrets \
  --from-literal=database-url="postgresql://user:pass@host:5432/ia2good" \
  --from-literal=secret-key="your-secret-key" \
  -n ia2good-production

# Create API keys secret
kubectl create secret generic ia2good-api-keys \
  --from-literal=openai-api-key="sk-..." \
  --from-literal=sendgrid-api-key="SG..." \
  -n ia2good-production
```

### 3. Create ConfigMaps
```bash
kubectl apply -f infrastructure/kubernetes/configmaps/configmaps.yaml
```

### 4. Deploy Services
```bash
# Deploy PostgreSQL and Redis (or use managed services)
kubectl apply -f infrastructure/kubernetes/services/services.yaml

# Deploy backend services
kubectl apply -f infrastructure/kubernetes/deployments/backends.yaml

# Configure ingress
kubectl apply -f infrastructure/kubernetes/ingress/ingress.yaml
```

### 5. Verify Deployment
```bash
# Check pods
kubectl get pods -n ia2good-production

# Check services
kubectl get svc -n ia2good-production

# Check ingress
kubectl get ingress -n ia2good-production

# View logs
kubectl logs -f deployment/ia2good-backend -n ia2good-production
```

## Terraform Deployment (AWS)

### 1. Initialize Terraform
```bash
cd infrastructure/terraform
terraform init
```

### 2. Plan Infrastructure
```bash
terraform plan -var-file="production.tfvars"
```

### 3. Apply Infrastructure
```bash
terraform apply -var-file="production.tfvars"
```

### 4. Get Outputs
```bash
terraform output
```

## CI/CD Pipeline

### GitHub Actions Setup

1. **Add Secrets to GitHub**
   - Go to Settings > Secrets and variables > Actions
   - Add required secrets:
     - `DOCKER_USERNAME`
     - `DOCKER_PASSWORD`
     - `KUBE_CONFIG`
     - `AWS_ACCESS_KEY_ID`
     - `AWS_SECRET_ACCESS_KEY`

2. **Push to Trigger Deployment**
   ```bash
   # Deploy to staging
   git push origin develop
   
   # Deploy to production
   git push origin main
   ```

## Health Checks

### Backend Health
```bash
curl https://api.ia2good.com/health
```

### Database Health
```bash
kubectl exec -it deployment/postgres -n ia2good-production -- psql -U ia2good -c "SELECT 1"
```

### Redis Health
```bash
kubectl exec -it deployment/redis -n ia2good-production -- redis-cli ping
```

## Monitoring

### Access Prometheus
```bash
kubectl port-forward svc/prometheus 9090:9090 -n ia2good-production
# Open http://localhost:9090
```

### Access Grafana
```bash
kubectl port-forward svc/grafana 3000:3000 -n ia2good-production
# Open http://localhost:3000
```

## Scaling

### Manual Scaling
```bash
# Scale backend deployment
kubectl scale deployment ia2good-backend --replicas=5 -n ia2good-production

# Scale specific module
kubectl scale deployment guardian-backend --replicas=3 -n ia2good-production
```

### Auto-scaling (HPA)
```bash
kubectl autoscale deployment ia2good-backend \
  --cpu-percent=70 \
  --min=2 \
  --max=10 \
  -n ia2good-production
```

## Backup & Restore

### Database Backup
```bash
# Create backup
kubectl exec -it deployment/postgres -n ia2good-production -- \
  pg_dump -U ia2good ia2good > backup-$(date +%Y%m%d).sql

# Restore backup
kubectl exec -i deployment/postgres -n ia2good-production -- \
  psql -U ia2good ia2good < backup-20231201.sql
```

### Redis Backup
```bash
# Create backup
kubectl exec -it deployment/redis -n ia2good-production -- \
  redis-cli BGSAVE

# Copy backup file
kubectl cp ia2good-production/redis:/data/dump.rdb ./redis-backup.rdb
```

## Rollback

### Kubernetes Rollback
```bash
# Rollback to previous version
kubectl rollout undo deployment/ia2good-backend -n ia2good-production

# Rollback to specific revision
kubectl rollout undo deployment/ia2good-backend --to-revision=2 -n ia2good-production

# Check rollout history
kubectl rollout history deployment/ia2good-backend -n ia2good-production
```

## Troubleshooting

### View Logs
```bash
# Backend logs
kubectl logs -f deployment/ia2good-backend -n ia2good-production

# Previous container logs
kubectl logs deployment/ia2good-backend --previous -n ia2good-production

# All containers in pod
kubectl logs pod/ia2good-backend-xxx --all-containers -n ia2good-production
```

### Debug Pod
```bash
# Get shell in pod
kubectl exec -it deployment/ia2good-backend -n ia2good-production -- /bin/bash

# Run commands
kubectl exec -it deployment/ia2good-backend -n ia2good-production -- python -c "import sys; print(sys.version)"
```

### Check Events
```bash
kubectl get events -n ia2good-production --sort-by='.lastTimestamp'
```

## Security Best Practices

1. **Never commit secrets** - Use secret management tools
2. **Use HTTPS** - Configure SSL/TLS certificates
3. **Enable RBAC** - Restrict Kubernetes access
4. **Regular updates** - Keep dependencies up to date
5. **Security scanning** - Use tools like Trivy for container scanning
6. **Network policies** - Restrict pod-to-pod communication
7. **Audit logging** - Enable Kubernetes audit logs

## Performance Optimization

1. **Database indexing** - Ensure proper indexes
2. **Redis caching** - Cache frequently accessed data
3. **CDN** - Use CDN for static assets
4. **Connection pooling** - Configure appropriate pool sizes
5. **Horizontal scaling** - Add more pods as needed
6. **Resource limits** - Set appropriate CPU/memory limits
