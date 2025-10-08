# IA2GOOD Platform Infrastructure README

This directory contains Infrastructure as Code (IaC) for the IA2GOOD platform.

## Directory Structure

```
infrastructure/
├── docker/
│   ├── docker-compose.full.yml    # Complete Docker Compose with all services
│   ├── Dockerfile.backend          # Backend microservices Dockerfile
│   └── Dockerfile.frontend         # Frontend Dockerfile
├── kubernetes/
│   ├── namespaces/                 # Kubernetes namespaces
│   ├── deployments/                # Service deployments
│   ├── services/                   # Service definitions
│   ├── ingress/                    # Ingress rules
│   ├── configmaps/                 # Configuration maps
│   └── volumes/                    # Persistent volume claims
├── terraform/                      # Cloud infrastructure (AWS/GCP)
├── prometheus/                     # Prometheus monitoring config
└── grafana/                        # Grafana dashboards

```

## Quick Start

### Development (Docker Compose)

```bash
# Start all services
docker-compose -f infrastructure/docker/docker-compose.full.yml up -d

# View logs
docker-compose -f infrastructure/docker/docker-compose.full.yml logs -f

# Stop all services
docker-compose -f infrastructure/docker/docker-compose.full.yml down
```

### Production (Kubernetes)

```bash
# Apply namespaces
kubectl apply -f infrastructure/kubernetes/namespaces/

# Apply shared services (database, redis, etc.)
kubectl apply -f infrastructure/kubernetes/deployments/

# Apply microservices
kubectl apply -f infrastructure/kubernetes/deployments/*.yaml

# Apply ingress rules
kubectl apply -f infrastructure/kubernetes/ingress/
```

## Services

### Core Infrastructure
- **PostgreSQL 16 + PostGIS**: Main database
- **Redis 7**: Cache and message broker
- **MinIO**: S3-compatible object storage

### Microservices
- **IA2GOOD API** (port 8001): Humanitarian aid module
- **Guardian API** (port 8002): Family safety monitoring
- **EduVerify API** (port 8003): Education verification
- **MedCare API** (port 8004): Telemedicine platform

### Supporting Services
- **Celery Workers**: Async task processing
- **Kong API Gateway**: API routing and management
- **Prometheus**: Metrics collection
- **Grafana**: Metrics visualization

## Environment Variables

Copy `.env.example` to `.env` and configure:

```bash
cp .env.example .env
```

Key variables:
- `DB_PASSWORD`: PostgreSQL password
- `SECRET_KEY`: Application secret key
- `OPENAI_API_KEY`: OpenAI API key
- `SENDGRID_API_KEY`: Email service key
- `TWILIO_ACCOUNT_SID`: SMS service credentials

## Monitoring

### Prometheus
Access at: http://localhost:9090

### Grafana
Access at: http://localhost:3001
- Default credentials: admin/admin

## Security

- All secrets must be stored in Kubernetes secrets or environment variables
- Never commit `.env` files to git
- Use HTTPS in production
- Enable authentication on all endpoints

## Scaling

### Horizontal Scaling
```bash
kubectl scale deployment ia2good-api --replicas=3 -n ia2good-prod
```

### Vertical Scaling
Update resource limits in deployment YAML files.

## Backup & Recovery

### Database Backup
```bash
kubectl exec -n shared-services postgres-0 -- pg_dump -U ia2good ia2good > backup.sql
```

### Restore
```bash
kubectl exec -i -n shared-services postgres-0 -- psql -U ia2good ia2good < backup.sql
```

## Troubleshooting

### View pod logs
```bash
kubectl logs -f deployment/ia2good-api -n ia2good-prod
```

### Check pod status
```bash
kubectl get pods -n ia2good-prod
```

### Describe deployment
```bash
kubectl describe deployment ia2good-api -n ia2good-prod
```

## Contributing

1. Test changes locally with Docker Compose
2. Update Kubernetes manifests if needed
3. Submit PR with infrastructure changes
4. Deployments happen automatically via CI/CD

## Support

For infrastructure issues, contact the DevOps team or create an issue in the repository.
