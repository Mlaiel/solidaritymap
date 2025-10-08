# IA2GOOD Platform - Deployment Guide

This guide covers deployment strategies for staging and production environments.

## 🎯 Deployment Options

### 1. Docker Compose (Development/Staging)
- **Use Case**: Small-scale deployments, staging environment
- **Complexity**: Low
- **Cost**: Minimal (single server)

### 2. Kubernetes (Production)
- **Use Case**: Production, high availability
- **Complexity**: Medium
- **Cost**: Moderate (managed Kubernetes)

### 3. Cloud Provider (AWS/GCP/Azure)
- **Use Case**: Enterprise production
- **Complexity**: High
- **Cost**: Variable (auto-scaling)

## 🐳 Docker Compose Deployment

### Prerequisites
- Docker 20.10+
- Docker Compose v2+
- 4GB RAM minimum
- 20GB disk space

### Steps

1. **Clone Repository**
```bash
git clone https://github.com/Mlaiel/ia2good.git
cd ia2good
```

2. **Configure Environment**
```bash
cp .env.example .env
# Edit .env with production values
nano .env
```

3. **Deploy All Services**
```bash
docker-compose -f docker-compose.full.yml up -d
```

4. **Verify Deployment**
```bash
# Check service status
docker-compose ps

# View logs
docker-compose logs -f

# Test health endpoints
curl http://localhost:8001/health
curl http://localhost:8002/health
curl http://localhost:8003/health
curl http://localhost:8004/health
```

5. **Run Database Migrations**
```bash
docker-compose exec ia2good-api alembic upgrade head
```

6. **Access Services**
- Frontend: http://localhost:3000
- IA2GOOD API: http://localhost:8001
- Guardian API: http://localhost:8002
- EduVerify API: http://localhost:8003
- MedCare API: http://localhost:8004
- Grafana: http://localhost:3001

## ☸️ Kubernetes Deployment

### Prerequisites
- Kubernetes cluster (EKS, GKE, AKS, or self-hosted)
- kubectl configured
- Helm 3+ (optional)
- cert-manager for SSL certificates

### Steps

1. **Create Namespaces**
```bash
kubectl apply -f infrastructure/kubernetes/namespaces/namespaces.yaml
```

2. **Create ConfigMaps**
```bash
kubectl apply -f infrastructure/kubernetes/configmaps/shared-config.yaml
```

3. **Create Secrets**
```bash
# Edit secrets with actual values
cp infrastructure/kubernetes/secrets/secrets.yaml secrets-prod.yaml
nano secrets-prod.yaml

# Apply secrets
kubectl apply -f secrets-prod.yaml
```

4. **Deploy Database and Cache**
```bash
# Create persistent volumes
kubectl apply -f infrastructure/kubernetes/volumes/pvc.yaml

# Deploy PostgreSQL
kubectl apply -f infrastructure/kubernetes/deployments/postgres.yaml

# Deploy Redis
kubectl apply -f infrastructure/kubernetes/deployments/redis.yaml

# Wait for databases to be ready
kubectl wait --for=condition=ready pod -l app=postgres -n shared-services --timeout=120s
kubectl wait --for=condition=ready pod -l app=redis -n shared-services --timeout=120s
```

5. **Run Database Migrations**
```bash
# Create a job for migrations
kubectl create job --from=cronjob/migrations migrate-initial -n ia2good-prod
kubectl logs -f job/migrate-initial -n ia2good-prod
```

6. **Deploy Microservices**
```bash
# Deploy all services
kubectl apply -f infrastructure/kubernetes/services/services.yaml

# Create deployments for each microservice
# (You'll need to create these deployment files based on your Docker images)
```

7. **Configure Ingress**
```bash
# Install cert-manager for SSL
kubectl apply -f https://github.com/cert-manager/cert-manager/releases/download/v1.13.0/cert-manager.yaml

# Apply ingress configuration
kubectl apply -f infrastructure/kubernetes/ingress/ingress.yaml
```

8. **Verify Deployment**
```bash
# Check all pods
kubectl get pods --all-namespaces

# Check services
kubectl get svc -n ia2good-prod

# Check ingress
kubectl get ingress -n ia2good-prod

# View logs
kubectl logs -f deployment/ia2good-api -n ia2good-prod
```

## ☁️ AWS Deployment with Terraform

### Prerequisites
- AWS CLI configured
- Terraform 1.5+
- kubectl

### Steps

1. **Initialize Terraform**
```bash
cd infrastructure/terraform
terraform init
```

2. **Create Production Variables**
```bash
cat > production.tfvars << 'TFVARS'
environment = "production"
aws_region  = "eu-west-1"
owner_email = "admin@ia2good.com"

# Cluster configuration
node_group_min_size     = 3
node_group_max_size     = 10
node_group_desired_size = 5

# Database configuration
db_instance_class       = "db.r5.xlarge"
db_allocated_storage    = 200

# Cache configuration
redis_node_type = "cache.r5.large"

# High availability
enable_multi_az = true
TFVARS
```

3. **Plan Infrastructure**
```bash
terraform plan -var-file="production.tfvars"
```

4. **Deploy Infrastructure**
```bash
terraform apply -var-file="production.tfvars"
```

5. **Configure kubectl**
```bash
aws eks update-kubeconfig --region eu-west-1 --name ia2good-eks-production
kubectl get nodes
```

6. **Deploy Application**
Follow Kubernetes deployment steps above.

## 🔄 CI/CD Pipeline

### GitHub Actions Workflow

The platform includes automated CI/CD workflows:

1. **Backend CI** (`.github/workflows/ci-backend.yml`)
   - Runs on every push/PR
   - Linting, type checking, tests
   - Security scanning
   - Docker image build

2. **Frontend CI** (`.github/workflows/ci-frontend.yml`)
   - Runs on every push/PR
   - ESLint, TypeScript checks
   - E2E tests with Playwright
   - Docker image build

3. **Deploy Staging** (`.github/workflows/deploy-staging.yml`)
   - Triggers on push to `develop` branch
   - Builds and pushes Docker images
   - Deploys to staging Kubernetes cluster
   - Runs smoke tests

4. **Deploy Production** (`.github/workflows/deploy-production.yml`)
   - Triggers on push to `main` branch
   - Requires manual approval
   - Blue-green deployment strategy
   - Automated rollback on failure

### Manual Deployment

If you need to deploy manually:

```bash
# Build images
docker build -f infrastructure/docker/Dockerfile.backend -t ia2good/backend:latest .
docker build -f infrastructure/docker/Dockerfile.frontend -t ia2good/frontend:latest .

# Push to registry
docker push ia2good/backend:latest
docker push ia2good/frontend:latest

# Update Kubernetes deployments
kubectl set image deployment/ia2good-api ia2good-api=ia2good/backend:latest -n ia2good-prod
kubectl rollout status deployment/ia2good-api -n ia2good-prod
```

## 🔒 Security Checklist

Before deploying to production:

- [ ] **Secrets**: All secrets stored in Kubernetes Secrets or external vault
- [ ] **SSL/TLS**: Valid SSL certificates configured (Let's Encrypt)
- [ ] **Firewall**: Network security groups properly configured
- [ ] **Database**: Strong passwords, encryption at rest enabled
- [ ] **Backups**: Automated backup strategy in place
- [ ] **Monitoring**: Prometheus + Grafana configured and alerting
- [ ] **Logging**: Centralized logging with ELK or CloudWatch
- [ ] **Access**: RBAC configured, principle of least privilege
- [ ] **Updates**: All dependencies up to date, security patches applied
- [ ] **Rate Limiting**: API rate limiting enabled
- [ ] **DDoS Protection**: CloudFlare or AWS Shield configured

## 📊 Post-Deployment Verification

### Health Checks

```bash
# Check all services
curl https://api.ia2good.com/ia2good/health
curl https://api.ia2good.com/guardian/health
curl https://api.ia2good.com/eduverify/health
curl https://api.ia2good.com/medcare/health

# Check frontend
curl https://ia2good.com
```

### Database Verification

```bash
kubectl exec -it deployment/postgres -n shared-services -- psql -U ia2good -d ia2good -c "SELECT COUNT(*) FROM users;"
```

### Monitoring

1. Access Grafana: https://monitoring.ia2good.com/grafana
2. Check dashboards for:
   - Request rate and latency
   - Error rates
   - Resource utilization
   - Database connections

### Load Testing

```bash
# Install hey
go install github.com/rakyll/hey@latest

# Test API endpoint
hey -n 1000 -c 10 https://api.ia2good.com/ia2good/health
```

## 🔄 Rollback Procedures

### Docker Compose Rollback

```bash
# Stop current version
docker-compose down

# Switch to previous version
git checkout <previous-commit>

# Redeploy
docker-compose up -d
```

### Kubernetes Rollback

```bash
# View rollout history
kubectl rollout history deployment/ia2good-api -n ia2good-prod

# Rollback to previous version
kubectl rollout undo deployment/ia2good-api -n ia2good-prod

# Rollback to specific revision
kubectl rollout undo deployment/ia2good-api --to-revision=2 -n ia2good-prod
```

### Database Rollback

```bash
# Rollback one migration
kubectl exec -it deployment/ia2good-api -n ia2good-prod -- alembic downgrade -1

# Rollback to specific version
kubectl exec -it deployment/ia2good-api -n ia2good-prod -- alembic downgrade <revision>
```

## 🔍 Monitoring and Alerts

### Prometheus Queries

```promql
# Request rate
rate(http_requests_total[5m])

# Error rate
rate(http_requests_total{status=~"5.."}[5m])

# 95th percentile latency
histogram_quantile(0.95, http_request_duration_seconds_bucket)
```

### Alert Rules

Create alert rules in Prometheus:

```yaml
groups:
  - name: api_alerts
    rules:
      - alert: HighErrorRate
        expr: rate(http_requests_total{status=~"5.."}[5m]) > 0.05
        for: 5m
        annotations:
          summary: "High error rate detected"
      
      - alert: HighLatency
        expr: histogram_quantile(0.95, http_request_duration_seconds_bucket) > 1
        for: 5m
        annotations:
          summary: "High latency detected"
```

## 📈 Scaling

### Horizontal Pod Autoscaler

```yaml
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: ia2good-api-hpa
  namespace: ia2good-prod
spec:
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: ia2good-api
  minReplicas: 3
  maxReplicas: 10
  metrics:
    - type: Resource
      resource:
        name: cpu
        target:
          type: Utilization
          averageUtilization: 70
```

### Database Scaling

```bash
# AWS RDS
aws rds modify-db-instance \
  --db-instance-identifier ia2good-postgres-production \
  --db-instance-class db.r5.2xlarge \
  --apply-immediately
```

## 💾 Backup and Restore

### Database Backup

```bash
# Create backup
kubectl exec -it deployment/postgres -n shared-services -- \
  pg_dump -U ia2good ia2good > backup-$(date +%Y%m%d).sql

# Upload to S3
aws s3 cp backup-$(date +%Y%m%d).sql s3://ia2good-backups/
```

### Database Restore

```bash
# Download from S3
aws s3 cp s3://ia2good-backups/backup-20250108.sql .

# Restore
kubectl exec -i deployment/postgres -n shared-services -- \
  psql -U ia2good ia2good < backup-20250108.sql
```

## 🆘 Disaster Recovery

### Full System Restore

1. **Provision Infrastructure**
   ```bash
   cd infrastructure/terraform
   terraform apply
   ```

2. **Deploy Application**
   ```bash
   kubectl apply -f infrastructure/kubernetes/
   ```

3. **Restore Database**
   ```bash
   # Restore from latest backup
   ```

4. **Verify Services**
   ```bash
   # Run health checks
   ```

## 📞 Support

For deployment issues:
- **Email**: ops@ia2good.com
- **Slack**: #ops channel
- **On-call**: Check PagerDuty

## 📚 Additional Resources

- [Kubernetes Documentation](https://kubernetes.io/docs/)
- [AWS EKS Best Practices](https://aws.github.io/aws-eks-best-practices/)
- [Docker Best Practices](https://docs.docker.com/develop/dev-best-practices/)
