# IA2GOOD Platform - Setup Guide

## Prerequisites

- Python 3.11+
- Node.js 20+
- PostgreSQL 15+ with PostGIS extension
- Redis 7+
- Docker & Docker Compose (recommended)

## Quick Start with Docker

1. **Clone the repository**
   ```bash
   git clone https://github.com/Mlaiel/ia2good.git
   cd ia2good
   ```

2. **Configure environment**
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

3. **Start services**
   ```bash
   docker-compose up -d
   ```

4. **Access the application**
   - Backend API: http://localhost:8000
   - Frontend: http://localhost:3000
   - API Documentation: http://localhost:8000/docs

## Manual Setup

### Backend Setup

1. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Setup database**
   ```bash
   # Create PostgreSQL database
   createdb ia2good
   
   # Run migrations
   cd microservices/ia2good
   alembic upgrade head
   ```

4. **Start backend server**
   ```bash
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

### Frontend Setup

1. **Install dependencies**
   ```bash
   npm install
   ```

2. **Start development server**
   ```bash
   npm run dev
   ```

## Database Migrations

### Create a new migration
```bash
cd microservices/ia2good
alembic revision --autogenerate -m "Description of changes"
```

### Apply migrations
```bash
alembic upgrade head
```

### Rollback migration
```bash
alembic downgrade -1
```

## Running Tests

### Backend Tests
```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=microservices --cov=shared-services

# Run specific test file
pytest tests/unit/test_auth.py
```

### Frontend Tests
```bash
# Run unit tests
npm test

# Run E2E tests
npm run test:e2e
```

## Development Workflow

1. Create a new branch
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. Make your changes and test locally

3. Run linters
   ```bash
   # Python
   black microservices/ shared-services/
   flake8 microservices/ shared-services/
   
   # JavaScript/TypeScript
   npm run lint
   ```

4. Commit and push
   ```bash
   git add .
   git commit -m "Description of changes"
   git push origin feature/your-feature-name
   ```

5. Create a pull request

## Troubleshooting

### Database connection issues
- Ensure PostgreSQL is running
- Check DATABASE_URL in .env
- Verify database credentials

### Redis connection issues
- Ensure Redis is running
- Check REDIS_URL in .env
- Test connection: `redis-cli ping`

### Port already in use
```bash
# Find process using port 8000
lsof -i :8000

# Kill the process
kill -9 <PID>
```

## Additional Resources

- [API Documentation](./api/)
- [Architecture Guide](./architecture/)
- [Deployment Guide](./deployment.md)
