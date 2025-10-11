# 🚀 Production Deployment Guide - IA2GOOD Platform

## Overview
This guide provides step-by-step instructions for deploying the complete IA2GOOD platform (all 4 modules) to production.

---

## 📋 Pre-Deployment Checklist

### ✅ Infrastructure Ready
- [ ] Kubernetes cluster provisioned (recommended: 3+ nodes, 8GB RAM each)
- [ ] PostgreSQL database configured (with PostGIS extension)
- [ ] Redis instance running
- [ ] SSL/TLS certificates obtained
- [ ] DNS records configured
- [ ] Load balancer configured
- [ ] Monitoring tools installed (Prometheus, Grafana)
- [ ] Backup strategy in place

### ✅ Security Checklist
- [ ] Security audit completed (`./security/security_audit.sh`)
- [ ] All HIGH severity issues resolved
- [ ] Secrets rotated and stored in secret manager
- [ ] API keys generated and secured
- [ ] Rate limiting configured
- [ ] CORS properly configured
- [ ] SSL/TLS enabled
- [ ] Debug mode disabled
- [ ] Database credentials secured
- [ ] Firewall rules configured

### ✅ Code Quality
- [ ] All tests passing (unit, integration, E2E)
- [ ] Code review completed
- [ ] Documentation up to date
- [ ] Performance testing completed
- [ ] Load testing passed
- [ ] Security scanning passed

### ✅ Compliance
- [ ] HIPAA compliance verified (MedCare module)
- [ ] GDPR compliance verified
- [ ] Data retention policies implemented
- [ ] Privacy policy updated
- [ ] Terms of service updated

---

## 🔧 Deployment Steps

### Step 1: Environment Configuration

```bash
# 1. Clone the repository
git clone https://github.com/Mlaiel/ia2good.git
cd ia2good

# 2. Create production environment file
cp .env.example .env.production

# 3. Update production configuration
nano .env.production
```

Required environment variables:
```bash
# Database
DATABASE_URL=postgresql://user:password@host:5432/ia2good
POSTGRES_PASSWORD=<strong-password>

# Redis
REDIS_URL=redis://redis:6379/0

# Security
SECRET_KEY=<generate-strong-secret>
JWT_ALGORITHM=HS256
JWT_ACCESS_TOKEN_EXPIRE_MINUTES=30

# API Keys
OPENAI_API_KEY=<your-key>
MAPBOX_TOKEN=<your-token>
TWILIO_ACCOUNT_SID=<your-sid>
TWILIO_AUTH_TOKEN=<your-token>
SENDGRID_API_KEY=<your-key>

# Monitoring
SENTRY_DSN=<your-dsn>

# Domains
API_DOMAIN=api.ia2good.com
FRONTEND_DOMAIN=ia2good.com

# Feature Flags
ENABLE_MODULE_IA2GOOD=true
ENABLE_MODULE_GUARDIAN=true
ENABLE_MODULE_EDUVERIFY=true
ENABLE_MODULE_MEDCARE=true
```

### Step 2: Build and Push Docker Images

```bash
# Build all module images
docker build -t ghcr.io/mlaiel/ia2good-ia2good:latest ./microservices/ia2good
docker build -t ghcr.io/mlaiel/ia2good-guardian:latest ./microservices/guardian-agent
docker build -t ghcr.io/mlaiel/ia2good-eduverify:latest ./microservices/eduverify
docker build -t ghcr.io/mlaiel/ia2good-medcare:latest ./microservices/medcare-ai
docker build -t ghcr.io/mlaiel/ia2good-frontend:latest .

# Push to container registry
docker push ghcr.io/mlaiel/ia2good-ia2good:latest
docker push ghcr.io/mlaiel/ia2good-guardian:latest
docker push ghcr.io/mlaiel/ia2good-eduverify:latest
docker push ghcr.io/mlaiel/ia2good-medcare:latest
docker push ghcr.io/mlaiel/ia2good-frontend:latest
```

### Step 3: Kubernetes Deployment

```bash
# 1. Create namespaces
kubectl apply -f kubernetes/namespaces.yaml

# 2. Create secrets
kubectl create secret generic database-secret \
  --from-literal=url=$DATABASE_URL \
  --namespace=ia2good-production

kubectl create secret generic api-keys-secret \
  --from-literal=jwt-secret=$SECRET_KEY \
  --from-literal=openai=$OPENAI_API_KEY \
  --namespace=ia2good-production

# 3. Apply ConfigMaps
kubectl apply -f kubernetes/configmaps/ --namespace=ia2good-production

# 4. Deploy services
kubectl apply -f kubernetes/deployments/ --namespace=ia2good-production

# 5. Verify deployments
kubectl get pods --namespace=ia2good-production
kubectl get services --namespace=ia2good-production

# 6. Check pod status
kubectl describe pod <pod-name> --namespace=ia2good-production
kubectl logs <pod-name> --namespace=ia2good-production
```

### Step 4: Database Migrations

```bash
# Run migrations
kubectl exec -it deployment/ia2good-api --namespace=ia2good-production -- \
  python -m alembic upgrade head

# Verify migrations
kubectl exec -it deployment/ia2good-api --namespace=ia2good-production -- \
  psql $DATABASE_URL -c "SELECT * FROM alembic_version;"
```

### Step 5: Configure Monitoring

```bash
# Deploy Prometheus
kubectl apply -f monitoring/prometheus/ --namespace=ia2good-monitoring

# Deploy Grafana
kubectl apply -f monitoring/grafana/ --namespace=ia2good-monitoring

# Access Grafana
kubectl port-forward service/grafana 3001:3000 --namespace=ia2good-monitoring
# Open http://localhost:3001
```

### Step 6: SSL/TLS Configuration

```bash
# Using cert-manager (recommended)
kubectl apply -f https://github.com/cert-manager/cert-manager/releases/download/v1.13.0/cert-manager.yaml

# Create certificate
cat <<EOF | kubectl apply -f -
apiVersion: cert-manager.io/v1
kind: Certificate
metadata:
  name: ia2good-tls
  namespace: ia2good-production
spec:
  secretName: ia2good-tls-secret
  issuerRef:
    name: letsencrypt-prod
    kind: ClusterIssuer
  dnsNames:
  - api.ia2good.com
  - ia2good.com
EOF
```

### Step 7: Health Checks

```bash
# Check all services
for service in ia2good guardian eduverify medcare; do
  echo "Checking $service..."
  curl -f https://api.ia2good.com/$service/health || echo "$service FAILED"
done

# Run E2E tests
pytest tests/e2e/ --host=https://api.ia2good.com
```

---

## 🔄 Rolling Updates

```bash
# Update a service (zero-downtime)
kubectl set image deployment/medcare-api \
  medcare-api=ghcr.io/mlaiel/ia2good-medcare:v2.0.0 \
  --namespace=ia2good-production

# Monitor rollout
kubectl rollout status deployment/medcare-api --namespace=ia2good-production

# Rollback if needed
kubectl rollout undo deployment/medcare-api --namespace=ia2good-production
```

---

## 📊 Monitoring & Alerting

### Prometheus Alerts
- Service downtime
- High error rates
- Slow response times
- Database connection issues
- Resource exhaustion

### Grafana Dashboards
- Platform overview
- Module-specific metrics
- Database performance
- API performance
- User activity

### Access Monitoring
```bash
# Prometheus: https://prometheus.ia2good.com
# Grafana: https://grafana.ia2good.com (default: admin/admin)
```

---

## 🔐 Security Best Practices

1. **Rotate Secrets Regularly**
   - JWT secrets every 90 days
   - Database passwords every 180 days
   - API keys as needed

2. **Enable Network Policies**
   ```bash
   kubectl apply -f kubernetes/network-policies/
   ```

3. **Regular Security Audits**
   ```bash
   ./security/security_audit.sh
   ```

4. **Monitor Access Logs**
   ```bash
   kubectl logs -f deployment/api-gateway --namespace=ia2good-production
   ```

---

## 💾 Backup & Recovery

### Automated Backups

```bash
# Database backup (daily at 2 AM)
kubectl create cronjob postgres-backup \
  --image=postgres:15 \
  --schedule="0 2 * * *" \
  --namespace=ia2good-production \
  -- /bin/bash -c "pg_dump $DATABASE_URL > /backups/$(date +%Y%m%d).sql"
```

### Manual Backup

```bash
# Backup database
kubectl exec deployment/postgres --namespace=ia2good-production -- \
  pg_dump -U ia2good ia2good > backup_$(date +%Y%m%d_%H%M%S).sql

# Backup to S3
aws s3 cp backup_*.sql s3://ia2good-backups/
```

### Restore

```bash
# Restore from backup
kubectl exec -i deployment/postgres --namespace=ia2good-production -- \
  psql -U ia2good ia2good < backup_20250101_020000.sql
```

---

## 📈 Scaling

### Horizontal Pod Autoscaling

```bash
# Auto-scale based on CPU
kubectl autoscale deployment medcare-api \
  --cpu-percent=70 \
  --min=3 \
  --max=10 \
  --namespace=ia2good-production

# Monitor autoscaling
kubectl get hpa --namespace=ia2good-production
```

### Manual Scaling

```bash
# Scale a deployment
kubectl scale deployment/medcare-api \
  --replicas=5 \
  --namespace=ia2good-production
```

---

## 🚨 Troubleshooting

### Common Issues

1. **Pod not starting**
   ```bash
   kubectl describe pod <pod-name> --namespace=ia2good-production
   kubectl logs <pod-name> --namespace=ia2good-production
   ```

2. **Database connection fails**
   ```bash
   kubectl exec -it deployment/ia2good-api --namespace=ia2good-production -- \
     psql $DATABASE_URL -c "SELECT 1;"
   ```

3. **High memory usage**
   ```bash
   kubectl top pods --namespace=ia2good-production
   ```

4. **Slow API responses**
   - Check Grafana dashboard
   - Review slow query logs
   - Scale up replicas

---

## 📞 Support Contacts

- **DevOps Team**: devops@ia2good.com
- **Security Team**: security@ia2good.com
- **On-Call**: +216-XXX-XXXX

---

## 🎉 Post-Deployment

1. ✅ Verify all services are running
2. ✅ Run smoke tests
3. ✅ Monitor logs for errors
4. ✅ Check Grafana dashboards
5. ✅ Verify SSL certificates
6. ✅ Test user workflows
7. ✅ Update documentation
8. ✅ Notify stakeholders

---

**Document Version**: 1.0  
**Last Updated**: January 2025  
**Author**: Senior DevOps Architect
