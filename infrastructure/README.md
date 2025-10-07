# 🏗️ IA2GOOD Infrastructure

This directory contains the infrastructure setup for the IA2GOOD platform.

## 📁 Structure

```
infrastructure/
├── docker/                 # Docker configurations
│   ├── Dockerfile.backend  # Backend Python/FastAPI image
│   ├── Dockerfile.frontend # Frontend React/Vite image
│   └── docker-compose.yml  # Development environment
├── kubernetes/            # Kubernetes manifests
│   ├── namespaces/       # Namespace definitions
│   ├── deployments/      # Deployment configurations
│   ├── services/         # Service definitions
│   ├── ingress/          # Ingress rules
│   └── configmaps/       # ConfigMaps
└── terraform/            # Infrastructure as Code
    ├── main.tf           # Main configuration
    ├── variables.tf      # Variable definitions
    └── outputs.tf        # Output values
```

## 🚀 Quick Start

### Development with Docker Compose

1. **Prerequisites**
   - Docker 24+ and Docker Compose
   - 8GB+ RAM available for containers

2. **Start all services**
   ```bash
   cd infrastructure/docker
   docker-compose up -d
   ```

3. **Check status**
   ```bash
   docker-compose ps
   ```

4. **View logs**
   ```bash
   docker-compose logs -f backend
   ```

5. **Stop services**
   ```bash
   docker-compose down
   ```

## 📦 Services

### Core Services

- **PostgreSQL** (port 5432): Main database with PostGIS extension
- **Redis** (port 6379): Cache and message queue
- **MinIO** (port 9000/9001): S3-compatible object storage

### Application Services

- **Backend API** (port 8000): FastAPI application
- **Frontend** (port 3000): React/Vite application
- **Celery Worker**: Async task processor

### Monitoring

- **Prometheus** (port 9090): Metrics collection
- **Grafana** (port 3001): Dashboards and visualization

## 🔧 Configuration

### Environment Variables

Create a `.env` file from `.env.example`:

```bash
cp .env.example .env
```

Update the following required variables:
- `SECRET_KEY`: JWT secret (min 32 characters)
- `DB_PASSWORD`: Database password
- `OPENAI_API_KEY`: OpenAI API key
- `SENDGRID_API_KEY`: SendGrid API key
- `TWILIO_*`: Twilio credentials

### Database Migrations

Run migrations after starting PostgreSQL:

```bash
alembic upgrade head
```

## 🏃‍♂️ Running in Production

### Kubernetes Deployment

1. **Configure kubectl**
   ```bash
   kubectl config use-context production
   ```

2. **Create namespace**
   ```bash
   kubectl apply -f kubernetes/namespaces/
   ```

3. **Deploy services**
   ```bash
   kubectl apply -f kubernetes/services/
   kubectl apply -f kubernetes/deployments/
   kubectl apply -f kubernetes/ingress/
   ```

4. **Check deployment**
   ```bash
   kubectl get pods -n ia2good
   ```

### Terraform (AWS/GCP)

1. **Initialize Terraform**
   ```bash
   cd terraform
   terraform init
   ```

2. **Plan deployment**
   ```bash
   terraform plan
   ```

3. **Apply configuration**
   ```bash
   terraform apply
   ```

## 🔒 Security

- All passwords should be stored in secrets management (AWS Secrets Manager, Vault)
- Use HTTPS in production with valid SSL certificates
- Enable authentication on all services
- Regular security updates for all containers

## 📊 Monitoring

Access monitoring dashboards:

- **Prometheus**: http://localhost:9090
- **Grafana**: http://localhost:3001 (default: admin/admin)

## 🧪 Testing

Run infrastructure tests:

```bash
pytest tests/integration/
```

## 🆘 Troubleshooting

### Service won't start

Check logs:
```bash
docker-compose logs service-name
```

### Database connection issues

Verify PostgreSQL is running:
```bash
docker-compose ps postgres
docker-compose exec postgres pg_isready
```

### Out of memory

Increase Docker memory limit to 8GB+ in Docker Desktop settings.

## 📚 Additional Resources

- [Docker Compose Documentation](https://docs.docker.com/compose/)
- [Kubernetes Documentation](https://kubernetes.io/docs/)
- [Terraform Documentation](https://www.terraform.io/docs/)
