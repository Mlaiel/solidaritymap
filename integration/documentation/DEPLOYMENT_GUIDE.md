# 🚀 Deployment Guide - iacherie Platform

Complete deployment guide for the integrated platform with 4 modules: IA2GOOD, Guardian, EduVerify, and MedCare.

## 📋 Prerequisites

### Infrastructure Requirements
- **Kubernetes Cluster**: v1.24+ (GKE, EKS, AKS, or self-hosted)
- **kubectl**: v1.24+
- **Helm**: v3.10+ (optional but recommended)
- **Docker**: v20.10+ (for building images)

### Resource Requirements (Production)
- **CPU**: Minimum 16 cores (recommended: 32 cores)
- **Memory**: Minimum 32GB RAM (recommended: 64GB)
- **Storage**: Minimum 200GB SSD
- **Network**: 1Gbps+ bandwidth

### External Services
- **PostgreSQL**: v14+ with PostGIS extension
- **Redis**: v7+
- **Object Storage**: S3-compatible (AWS S3, MinIO, etc.)
- **DNS Provider**: For domain management
- **SSL/TLS**: Let's Encrypt or commercial certificates

## 🏗️ Phase 1: Build Docker Images

### Build All Module Images

```bash
# IA2GOOD Module (to be created)
cd microservices/ia2good
docker build -t ia2good-api:latest .
docker tag ia2good-api:latest your-registry/ia2good-api:latest
docker push your-registry/ia2good-api:latest

# Guardian Module (to be created)
cd ../guardian-agent
docker build -t guardian-api:latest .
docker tag guardian-api:latest your-registry/guardian-api:latest
docker push your-registry/guardian-api:latest

# EduVerify Module (to be created)
cd ../eduverify
docker build -t eduverify-api:latest .
docker tag eduverify-api:latest your-registry/eduverify-api:latest
docker push your-registry/eduverify-api:latest

# MedCare Module
cd ../medcare-ai
docker build -t medcare-ai:latest .
docker tag medcare-ai:latest your-registry/medcare-ai:latest
docker push your-registry/medcare-ai:latest

# API Gateway
cd ../../integration/api-gateway
docker build -t iacherie-gateway:latest .
docker tag iacherie-gateway:latest your-registry/iacherie-gateway:latest
docker push your-registry/iacherie-gateway:latest
```

## 🗄️ Phase 2: Database Setup

### 1. Deploy PostgreSQL with PostGIS

```bash
# Apply Kubernetes manifests
kubectl apply -f integration/kubernetes/00-namespace-config.yaml
kubectl apply -f integration/kubernetes/01-database-redis.yaml

# Wait for PostgreSQL to be ready
kubectl wait --for=condition=ready pod -l app=postgres -n iacherie --timeout=300s
```

### 2. Run Database Migrations

```bash
# IA2GOOD Schema
kubectl exec -it postgres-0 -n iacherie -- psql -U ia2good -d ia2good < microservices/ia2good/schema.sql

# Guardian Schema
kubectl exec -it postgres-0 -n iacherie -- psql -U ia2good -d ia2good < microservices/guardian-agent/schema.sql

# EduVerify Schema
kubectl exec -it postgres-0 -n iacherie -- psql -U ia2good -d ia2good < microservices/eduverify/schema.sql

# MedCare Schema
kubectl exec -it postgres-0 -n iacherie -- psql -U ia2good -d ia2good < microservices/medcare-ai/database_setup.sql
```

## 🚀 Phase 3: Deploy Microservices

### 1. Deploy All Modules

```bash
# IA2GOOD
kubectl apply -f integration/kubernetes/02-ia2good-deployment.yaml

# Guardian & EduVerify
kubectl apply -f integration/kubernetes/03-guardian-eduverify-deployments.yaml

# MedCare
kubectl apply -f integration/kubernetes/04-medcare-deployment.yaml

# API Gateway & Ingress
kubectl apply -f integration/kubernetes/05-api-gateway-ingress.yaml
```

### 2. Verify Deployments

```bash
# Check all pods are running
kubectl get pods -n iacherie

# Check services
kubectl get svc -n iacherie

# Check ingress
kubectl get ingress -n iacherie
```

## 📊 Phase 4: Monitoring Setup

### 1. Deploy Prometheus & Grafana

```bash
# Deploy monitoring stack
kubectl apply -f integration/kubernetes/06-monitoring.yaml

# Wait for deployments
kubectl wait --for=condition=ready pod -l app=prometheus -n iacherie --timeout=300s
kubectl wait --for=condition=ready pod -l app=grafana -n iacherie --timeout=300s

# Get Grafana URL
kubectl get svc grafana-service -n iacherie
```

### 2. Configure Alertmanager

```bash
# Create alertmanager config
kubectl create configmap alertmanager-config \
  --from-file=integration/monitoring/alertmanager-config.yaml \
  -n iacherie

# Deploy alertmanager
kubectl apply -f integration/monitoring/alertmanager-deployment.yaml
```

### 3. Import Grafana Dashboards

1. Access Grafana: `http://<GRAFANA_IP>:3000`
2. Login (default: admin/admin)
3. Import dashboard: `integration/monitoring/grafana-dashboard.json`

## 🌐 Phase 5: DNS & SSL Configuration

### 1. Configure DNS Records

Add these DNS records pointing to your Ingress IP:

```
A  api.iacherie.com         → <INGRESS_IP>
A  ia2good.iacherie.com     → <INGRESS_IP>
A  guardian.iacherie.com    → <INGRESS_IP>
A  eduverify.iacherie.com   → <INGRESS_IP>
A  medcare.iacherie.com     → <INGRESS_IP>
```

### 2. Install Cert-Manager for SSL

```bash
# Install cert-manager
kubectl apply -f https://github.com/cert-manager/cert-manager/releases/download/v1.13.0/cert-manager.yaml

# Create ClusterIssuer
cat <<EOF | kubectl apply -f -
apiVersion: cert-manager.io/v1
kind: ClusterIssuer
metadata:
  name: letsencrypt-prod
spec:
  acme:
    server: https://acme-v02.api.letsencrypt.org/directory
    email: your-email@example.com
    privateKeySecretRef:
      name: letsencrypt-prod
    solvers:
    - http01:
        ingress:
          class: nginx
EOF
```

### 3. Verify SSL Certificates

```bash
kubectl get certificate -n iacherie
kubectl describe certificate iacherie-tls -n iacherie
```

## 🔐 Phase 6: Security Hardening

### 1. Update Secrets

```bash
# Generate secure passwords
export POSTGRES_PASSWORD=$(openssl rand -base64 32)
export REDIS_PASSWORD=$(openssl rand -base64 32)
export JWT_SECRET=$(openssl rand -base64 64)

# Update secrets
kubectl create secret generic iacherie-secrets \
  --from-literal=POSTGRES_PASSWORD=$POSTGRES_PASSWORD \
  --from-literal=REDIS_PASSWORD=$REDIS_PASSWORD \
  --from-literal=JWT_SECRET=$JWT_SECRET \
  -n iacherie \
  --dry-run=client -o yaml | kubectl apply -f -
```

### 2. Enable Network Policies

```bash
kubectl apply -f integration/security/network-policies.yaml
```

### 3. Configure RBAC

```bash
kubectl apply -f integration/security/rbac.yaml
```

## ✅ Phase 7: Validation & Testing

### 1. Health Checks

```bash
# Check all services
curl https://api.iacherie.com/health
curl https://ia2good.iacherie.com/health
curl https://guardian.iacherie.com/health
curl https://eduverify.iacherie.com/health
curl https://medcare.iacherie.com/health
```

### 2. Load Testing

```bash
# Install k6
brew install k6  # macOS
# or download from https://k6.io/docs/getting-started/installation/

# Run load test
k6 run integration/tests/load-test.js
```

### 3. End-to-End Tests

```bash
# Run E2E tests
cd integration/tests
npm install
npm run test:e2e
```

## 📈 Phase 8: Scaling Configuration

### 1. Configure Autoscaling

The HPA (Horizontal Pod Autoscaler) is already configured for:
- IA2GOOD: 2-10 replicas
- MedCare: 2-10 replicas
- Based on CPU (70%) and Memory (80%) utilization

### 2. Monitor Scaling

```bash
kubectl get hpa -n iacherie
kubectl describe hpa ia2good-hpa -n iacherie
```

## 🔄 Phase 9: Backup & Disaster Recovery

### 1. Setup Database Backups

```bash
# Create backup CronJob
kubectl apply -f integration/backup/postgres-backup-cronjob.yaml

# Manual backup
kubectl create job --from=cronjob/postgres-backup manual-backup-$(date +%Y%m%d) -n iacherie
```

### 2. Test Recovery

```bash
# Test restore procedure
kubectl apply -f integration/backup/restore-test.yaml
```

## 📊 Phase 10: Go-Live Checklist

### Pre-Launch
- [ ] All 4 modules deployed and healthy
- [ ] SSL certificates valid
- [ ] DNS records propagated
- [ ] Database migrations complete
- [ ] Monitoring dashboards configured
- [ ] Alerting configured and tested
- [ ] Backup jobs scheduled
- [ ] Load testing passed
- [ ] E2E tests passed
- [ ] Security audit completed

### Launch
- [ ] Enable production traffic
- [ ] Monitor all metrics
- [ ] Have incident response team ready
- [ ] Communication channels active (Slack, PagerDuty)

### Post-Launch (First 24h)
- [ ] Monitor error rates
- [ ] Check latency metrics
- [ ] Verify autoscaling behavior
- [ ] Review logs for anomalies
- [ ] User feedback collection

## 🆘 Troubleshooting

### Pod Not Starting

```bash
# Check pod status
kubectl describe pod <pod-name> -n iacherie

# Check logs
kubectl logs <pod-name> -n iacherie

# Check events
kubectl get events -n iacherie --sort-by='.lastTimestamp'
```

### Database Connection Issues

```bash
# Test connection from pod
kubectl exec -it <pod-name> -n iacherie -- psql -h postgres-service -U ia2good -d ia2good

# Check database logs
kubectl logs postgres-0 -n iacherie
```

### High Latency

```bash
# Check resource usage
kubectl top pods -n iacherie
kubectl top nodes

# Check HPA status
kubectl get hpa -n iacherie
```

## 📞 Support

For deployment issues:
- 📧 Email: devops@iacherie.com
- 💬 Slack: #iacherie-deployments
- 📖 Documentation: https://docs.iacherie.com

## 🔄 Rolling Updates

```bash
# Update image
kubectl set image deployment/medcare-api medcare=your-registry/medcare-ai:v1.1.0 -n iacherie

# Check rollout status
kubectl rollout status deployment/medcare-api -n iacherie

# Rollback if needed
kubectl rollout undo deployment/medcare-api -n iacherie
```

---

**Version**: 1.0.0  
**Last Updated**: 2024  
**Maintained by**: iacherie DevOps Team
