# IA2GOOD Platform - Developer Setup Guide

This guide will help you set up your local development environment for the IA2GOOD platform.

## 📋 Prerequisites

### Required Software

1. **Git** (v2.30+)
   ```bash
   git --version
   ```

2. **Docker** and **Docker Compose** (v20.10+)
   ```bash
   docker --version
   docker-compose --version
   ```

3. **Python** (v3.12+)
   ```bash
   python3 --version
   pip3 --version
   ```

4. **Node.js** and **npm** (v20+)
   ```bash
   node --version
   npm --version
   ```

5. **PostgreSQL Client** (optional, for direct database access)
   ```bash
   psql --version
   ```

### Recommended Tools

- **VS Code** with extensions:
  - Python
  - Pylance
  - Docker
  - ESLint
  - Prettier
  - GitLens
  - Thunder Client (API testing)

- **Postman** or **Insomnia** for API testing
- **TablePlus** or **pgAdmin** for database management
- **Redis Insight** for Redis monitoring

## 🚀 Quick Start

### 1. Clone the Repository

```bash
git clone https://github.com/Mlaiel/ia2good.git
cd ia2good
```

### 2. Copy Environment Variables

```bash
cp .env.example .env
```

Edit `.env` and update the following variables:
```bash
# Required for local development
SECRET_KEY=your-local-secret-key
DATABASE_URL=postgresql://ia2good:ia2good_password@localhost:5432/ia2good
REDIS_URL=redis://localhost:6379/0

# Optional: Add your API keys for full functionality
OPENAI_API_KEY=sk-...
TWILIO_ACCOUNT_SID=AC...
SENDGRID_API_KEY=SG...
```

### 3. Start Infrastructure Services

```bash
# Start PostgreSQL, Redis, MinIO, and monitoring tools
docker-compose up -d postgres redis minio prometheus grafana
```

Wait for services to be ready (~30 seconds):
```bash
docker-compose ps
```

### 4. Set Up Python Virtual Environment

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 5. Run Database Migrations

```bash
cd database
alembic upgrade head
cd ..
```

### 6. Seed Database (Optional)

```bash
python database/seeds/seed_data.py
```

This creates test users:
- **admin@ia2good.com** / admin123
- **volunteer@ia2good.com** / volunteer123
- **doctor@ia2good.com** / doctor123

### 7. Start Backend Services

Open separate terminal windows for each service:

**IA2GOOD Service (Terminal 1):**
```bash
cd microservices/ia2good
uvicorn main:app --reload --port 8001
```

**Guardian Service (Terminal 2):**
```bash
cd microservices/guardian-agent
uvicorn main:app --reload --port 8002
```

**EduVerify Service (Terminal 3):**
```bash
cd microservices/eduverify
uvicorn main:app --reload --port 8003
```

**MedCare Service (Terminal 4):**
```bash
cd microservices/medcare-ai
uvicorn main:app --reload --port 8004
```

### 8. Start Frontend

```bash
# In a new terminal
npm install
npm run dev
```

The frontend will be available at http://localhost:3000

## ✅ Verify Installation

### Check Backend Services

```bash
# IA2GOOD
curl http://localhost:8001/health

# Guardian
curl http://localhost:8002/health

# EduVerify
curl http://localhost:8003/health

# MedCare
curl http://localhost:8004/health
```

All should return:
```json
{"status": "healthy"}
```

### Check Database Connection

```bash
psql -h localhost -U ia2good -d ia2good -c "SELECT version();"
```

### Check Redis Connection

```bash
redis-cli ping
# Should return: PONG
```

### Access Monitoring Tools

- **Prometheus**: http://localhost:9090
- **Grafana**: http://localhost:3001 (admin/admin)
- **MinIO Console**: http://localhost:9001 (minioadmin/minioadmin)

## 🛠️ Development Workflow

### Running Tests

```bash
# Run all backend tests
pytest tests/

# Run specific test file
pytest tests/unit/test_auth.py

# Run with coverage
pytest --cov=microservices --cov-report=html
```

### Code Formatting

```bash
# Format Python code
black microservices/ shared-services/

# Check Python code style
flake8 microservices/ shared-services/

# Type checking
mypy microservices/ shared-services/
```

### Frontend Development

```bash
# Run Next.js dev server
npm run dev

# Run linting
npm run lint

# Run type checking
npm run type-check

# Run tests
npm run test
```

### Database Operations

**Create a new migration:**
```bash
cd database
alembic revision --autogenerate -m "Description of changes"
```

**Apply migrations:**
```bash
alembic upgrade head
```

**Rollback migration:**
```bash
alembic downgrade -1
```

**Reset database (development only):**
```bash
docker-compose down -v postgres
docker-compose up -d postgres
sleep 10
alembic upgrade head
python database/seeds/seed_data.py
```

## 🐛 Debugging

### Enable Debug Logging

In `.env`:
```bash
DEBUG=true
LOG_LEVEL=DEBUG
```

### Debug with VS Code

Create `.vscode/launch.json`:
```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Python: FastAPI",
      "type": "python",
      "request": "launch",
      "module": "uvicorn",
      "args": [
        "microservices.ia2good.main:app",
        "--reload",
        "--port",
        "8001"
      ],
      "jinja": true,
      "justMyCode": false
    }
  ]
}
```

### View Logs

```bash
# Backend service logs
tail -f logs/ia2good.log

# Docker service logs
docker-compose logs -f postgres
docker-compose logs -f redis

# All services
docker-compose logs -f
```

## 📚 Common Tasks

### Adding a New API Endpoint

1. Create route in `microservices/<service>/routes/`
2. Add business logic in `microservices/<service>/services/`
3. Create tests in `tests/unit/`
4. Update API documentation

### Adding a Database Model

1. Create model in `microservices/shared/models/`
2. Import in `database/alembic/env.py`
3. Generate migration: `alembic revision --autogenerate -m "Add new model"`
4. Apply migration: `alembic upgrade head`

### Adding a Shared Service

1. Create service in `shared-services/<service-name>/`
2. Add to `shared-services/<service-name>/__init__.py`
3. Install in microservices that need it
4. Write unit tests

## 🔧 Troubleshooting

### Issue: Port Already in Use

```bash
# Find process using port
lsof -i :8001
# Kill process
kill -9 <PID>
```

### Issue: Database Connection Failed

```bash
# Check if PostgreSQL is running
docker-compose ps postgres

# Restart PostgreSQL
docker-compose restart postgres

# Check logs
docker-compose logs postgres
```

### Issue: Redis Connection Failed

```bash
# Check if Redis is running
docker-compose ps redis

# Test connection
redis-cli ping

# Restart Redis
docker-compose restart redis
```

### Issue: Import Errors

```bash
# Ensure virtual environment is activated
source venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt

# Add project root to PYTHONPATH
export PYTHONPATH="${PYTHONPATH}:/path/to/ia2good"
```

### Issue: Frontend Build Errors

```bash
# Clear Next.js cache
rm -rf .next

# Clear node_modules and reinstall
rm -rf node_modules package-lock.json
npm install

# Clear npm cache
npm cache clean --force
```

## 🧪 Running Specific Test Scenarios

### Test Authentication Flow

```bash
# Register a user
curl -X POST http://localhost:8001/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"test123","full_name":"Test User"}'

# Login
curl -X POST http://localhost:8001/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"test123"}'

# Use token for authenticated request
curl http://localhost:8001/profile \
  -H "Authorization: Bearer <token>"
```

### Test File Upload

```bash
curl -X POST http://localhost:8001/files/upload \
  -H "Authorization: Bearer <token>" \
  -F "file=@/path/to/image.jpg"
```

### Test AI Integration

```bash
curl -X POST http://localhost:8001/ai/complete \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{"prompt":"Summarize this humanitarian case","model":"gpt-4"}'
```

## 📊 Performance Testing

### Load Testing with Locust

```bash
# Install Locust
pip install locust

# Create locustfile.py
cat > locustfile.py << 'LOCUST'
from locust import HttpUser, task, between

class APIUser(HttpUser):
    wait_time = between(1, 3)
    
    @task
    def health_check(self):
        self.client.get("/health")
LOCUST

# Run load test
locust -f locustfile.py --host=http://localhost:8001
```

Open http://localhost:8089 to configure and run tests.

## 🎯 Best Practices

1. **Always work in a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Write tests for new features**
   - Aim for >80% code coverage
   - Test edge cases and error handling

3. **Follow code style guidelines**
   - Use Black for Python formatting
   - Use Prettier for JavaScript/TypeScript
   - Run linters before committing

4. **Keep dependencies up to date**
   ```bash
   pip list --outdated
   npm outdated
   ```

5. **Document your code**
   - Add docstrings to functions
   - Update README when adding features
   - Keep API documentation current

## 🤝 Getting Help

- **Documentation**: Check `docs/` directory
- **Issues**: GitHub Issues for bug reports
- **Discussions**: GitHub Discussions for questions
- **Slack**: Join our developer Slack channel
- **Email**: dev@ia2good.com

## 📚 Additional Resources

- [Architecture Overview](../architecture/SYSTEM_OVERVIEW.md)
- [API Documentation](../api/README.md)
- [Deployment Guide](./DEPLOYMENT_GUIDE.md)
- [Troubleshooting Guide](./TROUBLESHOOTING.md)

Happy coding! 🚀
