# MedCare-AI Deployment Guide

## Overview

This guide covers the complete deployment of the MedCare-AI telemedicine microservice, from development to production.

## Prerequisites

### System Requirements
- **OS**: Linux (Ubuntu 20.04+ recommended) or macOS
- **Python**: 3.9+
- **Node.js**: 18+
- **PostgreSQL**: 13+
- **Redis**: 6+
- **Docker**: 20.10+ (optional but recommended)
- **Kubernetes**: 1.24+ (for production)

### Required Accounts
- PostgreSQL database (managed or self-hosted)
- Redis instance
- **Optional**: Twilio account for video calls
- **Optional**: S3/GCS bucket for ML models and file storage
- **Optional**: Sentry account for error tracking

## Environment Setup

### 1. Clone Repository

```bash
git clone https://github.com/Mlaiel/ia2good.git
cd ia2good/microservices/medcare-ai
```

### 2. Install Python Dependencies

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Install Optional ML Dependencies

For full ML capabilities:

```bash
pip install numpy scikit-learn tensorflow Pillow
```

### 4. Configure Environment Variables

Create `.env` file:

```bash
# Database
DATABASE_URL=postgresql://user:password@localhost:5432/ia2good
DATABASE_POOL_SIZE=10

# Authentication
JWT_SECRET=your-secret-key-change-in-production
JWT_ALGORITHM=HS256
JWT_EXPIRATION_HOURS=24

# Redis
REDIS_URL=redis://localhost:6379/0
REDIS_CACHE_TTL=3600

# WebRTC (Choose one)
WEBRTC_PROVIDER=jitsi  # or 'twilio'
ENABLE_VIDEO_CALLS=true

# Jitsi Configuration
JITSI_DOMAIN=meet.jit.si
JITSI_APP_ID=
JITSI_APP_SECRET=

# Twilio Configuration (if using Twilio)
TWILIO_ACCOUNT_SID=
TWILIO_API_KEY=
TWILIO_API_SECRET=

# File Storage
UPLOAD_DIR=/tmp/medcare-uploads
MAX_UPLOAD_SIZE_MB=10

# ML Models
ML_MODELS_DIR=ml_models
ENABLE_ML_MODELS=false  # Set to true when models are trained

# Monitoring
ENABLE_SENTRY=false
SENTRY_DSN=

# Logging
LOG_LEVEL=INFO
LOG_FORMAT=json
```

### 5. Database Setup

Run migrations:

```bash
# From repository root
psql -U postgres -d ia2good -f database/migrations/004_medcare_tables.sql
```

Or using a migration tool:

```bash
# Using Alembic (if configured)
alembic upgrade head
```

### 6. Verify Installation

```bash
python -c "import fastapi, uvicorn, pydantic; print('Dependencies OK')"
```

## Development Deployment

### Run Locally

```bash
cd microservices/medcare-ai
uvicorn main:app --reload --host 0.0.0.0 --port 8004
```

Access API:
- **Health**: http://localhost:8004/health
- **Docs**: http://localhost:8004/docs
- **OpenAPI**: http://localhost:8004/openapi.json

### Run Tests

```bash
pytest tests/ -v --cov=.
```

## Docker Deployment

### Build Image

```bash
docker build -t ia2good/medcare-ai:latest .
```

### Run Container

```bash
docker run -d \
  --name medcare-ai \
  -p 8004:8004 \
  --env-file .env \
  ia2good/medcare-ai:latest
```

### Docker Compose

Add to `docker-compose.yml`:

```yaml
services:
  medcare-ai:
    build: ./microservices/medcare-ai
    container_name: medcare-ai
    ports:
      - "8004:8004"
    environment:
      - DATABASE_URL=postgresql://postgres:password@postgres:5432/ia2good
      - REDIS_URL=redis://redis:6379/0
      - JWT_SECRET=${JWT_SECRET}
    depends_on:
      - postgres
      - redis
    volumes:
      - ./microservices/medcare-ai/ml_models:/app/ml_models
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8004/health"]
      interval: 30s
      timeout: 10s
      retries: 3
```

Run:

```bash
docker-compose up -d medcare-ai
```

## Kubernetes Deployment

### Create Namespace

```bash
kubectl create namespace ia2good
```

### Create Secrets

```bash
kubectl create secret generic medcare-secrets \
  --from-literal=database-url="postgresql://..." \
  --from-literal=jwt-secret="your-secret" \
  --from-literal=redis-url="redis://..." \
  -n ia2good
```

### Deploy

```bash
kubectl apply -f kubernetes/medcare-deployment.yaml -n ia2good
kubectl apply -f kubernetes/medcare-service.yaml -n ia2good
```

### Verify Deployment

```bash
kubectl get pods -n ia2good
kubectl logs -f deployment/medcare-ai -n ia2good
```

## ML Model Deployment

### 1. Train Models

```bash
cd ml_models/training
python train_symptom_classifier.py
python train_skin_model.py
python train_xray_model.py
```

### 2. Upload to Storage (Production)

```bash
# Using AWS CLI
aws s3 cp ml_models/symptom_classifier.pkl s3://ia2good-models/medcare/
aws s3 cp ml_models/skin_condition_model.h5 s3://ia2good-models/medcare/
aws s3 cp ml_models/xray_analyzer.h5 s3://ia2good-models/medcare/
```

### 3. Download in Production

Add to deployment script:

```bash
aws s3 sync s3://ia2good-models/medcare/ /app/ml_models/
```

Or use init container in Kubernetes:

```yaml
initContainers:
  - name: download-models
    image: amazon/aws-cli
    command:
      - sh
      - -c
      - aws s3 sync s3://ia2good-models/medcare/ /models/
    volumeMounts:
      - name: models
        mountPath: /models
```

## Production Checklist

### Pre-Deployment

- [ ] All environment variables configured
- [ ] Database migrations applied
- [ ] SSL certificates obtained (Let's Encrypt)
- [ ] ML models trained and uploaded
- [ ] Security audit completed
- [ ] Load testing completed
- [ ] Monitoring configured (Prometheus, Grafana)
- [ ] Logging configured (ELK Stack)
- [ ] Backup strategy in place
- [ ] Disaster recovery plan documented

### Deployment

- [ ] Deploy to staging first
- [ ] Run smoke tests
- [ ] Monitor error rates
- [ ] Check performance metrics
- [ ] Verify database connections
- [ ] Test video calls
- [ ] Validate API endpoints
- [ ] Check cross-module integration

### Post-Deployment

- [ ] Monitor for 24 hours
- [ ] Check error logs
- [ ] Verify uptime
- [ ] Test user workflows
- [ ] Gather initial metrics
- [ ] Update documentation
- [ ] Notify team of completion

## Monitoring & Maintenance

### Health Checks

```bash
# Check service health
curl http://api.ia2good.com/medcare/health

# Check database connection
curl http://api.ia2good.com/medcare/health/db

# Check Redis connection
curl http://api.ia2good.com/medcare/health/redis
```

### Metrics

Monitor these key metrics:

- **Availability**: >99.5% uptime
- **Latency**: P95 <2s, P99 <5s
- **Error Rate**: <1%
- **Throughput**: Requests per second
- **Database**: Connection pool usage
- **ML Models**: Inference latency <200ms

### Logs

```bash
# Kubernetes
kubectl logs -f deployment/medcare-ai -n ia2good

# Docker
docker logs -f medcare-ai

# Direct
tail -f /var/log/medcare-ai/app.log
```

### Scaling

#### Horizontal Scaling

```bash
# Kubernetes
kubectl scale deployment medcare-ai --replicas=5 -n ia2good

# Docker Compose
docker-compose up -d --scale medcare-ai=5
```

#### Auto-scaling (Kubernetes)

```yaml
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: medcare-ai-hpa
spec:
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: medcare-ai
  minReplicas: 2
  maxReplicas: 10
  metrics:
  - type: Resource
    resource:
      name: cpu
      target:
        type: Utilization
        averageUtilization: 70
```

## Troubleshooting

### Service Won't Start

1. Check logs: `kubectl logs deployment/medcare-ai`
2. Verify environment variables
3. Test database connection
4. Check port availability

### High Latency

1. Check database connection pool
2. Verify Redis cache is working
3. Monitor ML model inference time
4. Check network latency

### Video Calls Failing

1. Verify WebRTC provider configuration
2. Check Twilio/Jitsi credentials
3. Test TURN/STUN servers
4. Check firewall rules

### Database Issues

1. Check connection string
2. Verify migrations applied
3. Check connection pool exhaustion
4. Monitor slow queries

## Rollback Procedure

If issues occur in production:

```bash
# Kubernetes
kubectl rollout undo deployment/medcare-ai -n ia2good

# Docker
docker-compose down
git checkout <previous-tag>
docker-compose up -d
```

## Security Considerations

- [ ] Use HTTPS only
- [ ] Rotate JWT secrets regularly
- [ ] Enable rate limiting
- [ ] Implement CORS properly
- [ ] Sanitize user inputs
- [ ] Encrypt sensitive data at rest
- [ ] Use secure WebSocket connections
- [ ] Comply with HIPAA/GDPR
- [ ] Regular security audits
- [ ] Keep dependencies updated

## Support & Documentation

- **API Docs**: https://api.ia2good.com/medcare/docs
- **Repository**: https://github.com/Mlaiel/ia2good
- **Issues**: https://github.com/Mlaiel/ia2good/issues
- **Wiki**: https://github.com/Mlaiel/ia2good/wiki

---

**Last Updated**: January 2025  
**Version**: 1.0.0  
**Status**: Production Ready (pending ML model training)
