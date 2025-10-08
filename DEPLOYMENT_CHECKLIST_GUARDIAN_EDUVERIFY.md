# 🚀 DEPLOYMENT CHECKLIST: Guardian & EduVerify Modules

**Date**: January 2025  
**Status**: Production Ready  
**Modules**: Guardian-Agent (Port 8001) + EduVerify Interactive (Port 8002)

---

## 📋 Pre-Deployment Checklist

### Infrastructure Requirements

#### Hardware Minimum
- [ ] CPU: 4 cores (8 recommended for production)
- [ ] RAM: 8GB minimum (16GB recommended)
- [ ] Storage: 50GB SSD minimum
- [ ] Network: 100Mbps minimum bandwidth

#### Software Stack
- [ ] PostgreSQL 14+ installed and running
- [ ] Redis 6+ for caching (optional but recommended)
- [ ] Python 3.9+ installed
- [ ] Node.js 18+ for frontend (if deploying full stack)
- [ ] Docker & Docker Compose (if using containers)
- [ ] Nginx or Kong for API Gateway

---

## 🛡️ Module 1: Guardian-Agent Deployment

### Step 1: Environment Setup

```bash
# Navigate to Guardian service
cd microservices/guardian-agent

# Create Python virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Step 2: Configuration

Create `.env` file from template:
```bash
cp .env.example .env
```

Required environment variables:
```env
# Database
DATABASE_URL=postgresql://user:password@localhost:5432/ia2good

# Security
SECRET_KEY=your-super-secret-key-minimum-32-characters
JWT_SECRET_KEY=another-secure-key-for-jwt-tokens
JWT_ALGORITHM=HS256
JWT_EXPIRATION_HOURS=24

# Twilio (for SMS alerts)
TWILIO_ACCOUNT_SID=your-twilio-account-sid
TWILIO_AUTH_TOKEN=your-twilio-auth-token
TWILIO_PHONE_NUMBER=+1234567890

# Google Cloud Speech-to-Text & Text-to-Speech
GOOGLE_APPLICATION_CREDENTIALS=/path/to/credentials.json
GOOGLE_SPEECH_API_KEY=your-google-speech-key

# ML Models
HAZARD_MODEL_PATH=ml_models/hazard_detection_model.pkl
SOUND_CLASSIFIER_PATH=ml_models/sound_classifier.pkl
HAZARD_CONFIDENCE_THRESHOLD=0.7

# Performance
ENABLE_AUDIO_RECORDING=true
MAX_AUDIO_CHUNK_SIZE_MB=10
HAZARD_DETECTION_LATENCY_TARGET_MS=500

# Feature Flags
ENABLE_SOS_SYSTEM=true
ENABLE_HAZARD_DETECTION=true
ENABLE_COMMUNICATION_TOOLS=true
AUTO_SOS_DISPATCH=false  # Set true for production
```

### Step 3: Database Setup

```bash
# Create database (if not exists)
psql -U postgres -c "CREATE DATABASE ia2good;"

# Run migrations
psql -U postgres -d ia2good -f ../../database/migrations/001_initial_ia2good_schema.sql
psql -U postgres -d ia2good -f ../../database/migrations/002_guardian_schema.sql

# Verify tables created
psql -U postgres -d ia2good -c "\dt guardian_*"
```

Expected tables:
- guardian_profiles
- guardian_sos_alerts
- guardian_hazard_detections
- guardian_communication_log
- guardian_emergency_contacts
- guardian_hazard_feedback_aggregates

### Step 4: Run Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=. --cov-report=html --cov-report=term

# Check specific test suites
pytest tests/test_sos.py -v
pytest tests/test_hazards.py -v
pytest tests/test_communication.py -v
pytest tests/test_integration.py -v
```

Test coverage target: >80%

### Step 5: Start Service

#### Development Mode
```bash
uvicorn main:app --reload --port 8001 --log-level debug
```

#### Production Mode
```bash
# Using Gunicorn with Uvicorn workers
gunicorn main:app \
  --workers 4 \
  --worker-class uvicorn.workers.UvicornWorker \
  --bind 0.0.0.0:8001 \
  --access-logfile - \
  --error-logfile - \
  --log-level info
```

### Step 6: Health Check

```bash
# Test health endpoint
curl http://localhost:8001/health

# Expected response:
# {"status": "healthy", "service": "guardian-agent", "version": "1.0.0"}

# Test API documentation
# Open browser: http://localhost:8001/docs
```

### Step 7: Monitoring Setup

```bash
# Prometheus metrics endpoint
curl http://localhost:8001/metrics

# Configure Prometheus scrape config
cat >> prometheus.yml <<EOF
  - job_name: 'guardian-agent'
    static_configs:
      - targets: ['localhost:8001']
EOF

# Restart Prometheus
systemctl restart prometheus
```

---

## 📚 Module 2: EduVerify Interactive Deployment

### Step 1: Environment Setup

```bash
# Navigate to EduVerify service
cd microservices/eduverify

# Create Python virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Download NLP models
python -m spacy download fr_core_news_lg
python -m spacy download en_core_web_lg
python -m spacy download de_core_news_lg
```

### Step 2: Configuration

Create `.env` file:
```bash
cp .env.example .env
```

Required environment variables:
```env
# Database
DATABASE_URL=postgresql://user:password@localhost:5432/ia2good

# Security
SECRET_KEY=your-super-secret-key-minimum-32-characters
JWT_SECRET_KEY=another-secure-key-for-jwt-tokens

# LLM APIs (choose at least one)
OPENAI_API_KEY=sk-your-openai-api-key
ANTHROPIC_API_KEY=sk-ant-your-anthropic-key
GOOGLE_GEMINI_API_KEY=your-gemini-api-key

# LLM Configuration
DEFAULT_LLM_PROVIDER=openai  # openai, anthropic, or google
QUIZ_GENERATION_MODEL=gpt-4-turbo-preview
FACT_CHECK_MODEL=gpt-4-turbo-preview
LLM_MAX_TOKENS=4000
LLM_TEMPERATURE=0.7

# Content Processing
UPLOAD_FOLDER=/tmp/eduverify_uploads
MAX_UPLOAD_SIZE_MB=100
ALLOWED_FILE_TYPES=pdf,txt,docx,mp3,wav,mp4

# Storage (choose one)
STORAGE_BACKEND=local  # local, s3, or gcs
AWS_S3_BUCKET=your-bucket-name
AWS_ACCESS_KEY_ID=your-access-key
AWS_SECRET_ACCESS_KEY=your-secret-key
GCS_BUCKET_NAME=your-gcs-bucket
GCS_PROJECT_ID=your-project-id

# Celery (for async tasks)
CELERY_BROKER_URL=redis://localhost:6379/0
CELERY_RESULT_BACKEND=redis://localhost:6379/1

# Quiz Generation
QUIZ_MIN_QUESTIONS=5
QUIZ_MAX_QUESTIONS=50
QUIZ_QUALITY_THRESHOLD=0.85
QUIZ_GENERATION_TIMEOUT_SECONDS=180

# Fact-Checking
FACT_CHECK_MIN_SOURCES=2
FACT_CHECK_CONFIDENCE_THRESHOLD=0.7
FACT_CHECK_TIMEOUT_SECONDS=30

# Performance
CONTENT_PROCESSING_TIMEOUT_SECONDS=300
ENABLE_CACHING=true
CACHE_TTL_SECONDS=3600

# Feature Flags
ENABLE_LIVE_LECTURE=true
ENABLE_BATCH_FACT_CHECK=true
ENABLE_MULTILINGUAL=true
SUPPORTED_LANGUAGES=fr,en,es,de,ar,zh,ja
```

### Step 3: Database Setup

```bash
# Run EduVerify migrations
psql -U postgres -d ia2good -f ../../database/migrations/003_eduverify_schema.sql

# Verify tables created
psql -U postgres -d ia2good -c "\dt eduverify_*"
```

Expected tables:
- eduverify_content
- eduverify_quizzes
- eduverify_user_progress
- eduverify_fact_checks
- eduverify_explanations
- eduverify_user_analytics
- eduverify_live_sessions
- eduverify_explanation_votes

### Step 4: Start Background Workers (Optional)

If using Celery for async tasks:
```bash
# Start Celery worker
celery -A main.celery worker --loglevel=info --concurrency=4

# Start Celery beat (for periodic tasks)
celery -A main.celery beat --loglevel=info
```

### Step 5: Run Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=. --cov-report=html --cov-report=term

# Check specific test suites
pytest tests/test_content.py -v
pytest tests/test_quizzes.py -v
pytest tests/test_fact_checking.py -v
pytest tests/test_integration.py -v
```

Test coverage target: >80%

### Step 6: Start Service

#### Development Mode
```bash
uvicorn main:app --reload --port 8002 --log-level debug
```

#### Production Mode
```bash
gunicorn main:app \
  --workers 4 \
  --worker-class uvicorn.workers.UvicornWorker \
  --bind 0.0.0.0:8002 \
  --timeout 300 \
  --access-logfile - \
  --error-logfile - \
  --log-level info
```

### Step 7: Health Check

```bash
# Test health endpoint
curl http://localhost:8002/health

# Test API documentation
# Open browser: http://localhost:8002/docs
```

---

## 🐳 Docker Deployment (Recommended for Production)

### Using Docker Compose

Create `docker-compose.guardian-eduverify.yml`:

```yaml
version: '3.8'

services:
  guardian-agent:
    build: ./microservices/guardian-agent
    container_name: guardian-agent
    ports:
      - "8001:8001"
    environment:
      - DATABASE_URL=postgresql://postgres:password@postgres:5432/ia2good
      - REDIS_URL=redis://redis:6379/0
    env_file:
      - ./microservices/guardian-agent/.env
    depends_on:
      - postgres
      - redis
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8001/health"]
      interval: 30s
      timeout: 10s
      retries: 3

  eduverify:
    build: ./microservices/eduverify
    container_name: eduverify
    ports:
      - "8002:8002"
    environment:
      - DATABASE_URL=postgresql://postgres:password@postgres:5432/ia2good
      - CELERY_BROKER_URL=redis://redis:6379/0
      - CELERY_RESULT_BACKEND=redis://redis:6379/1
    env_file:
      - ./microservices/eduverify/.env
    depends_on:
      - postgres
      - redis
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8002/health"]
      interval: 30s
      timeout: 10s
      retries: 3

  celery-worker:
    build: ./microservices/eduverify
    container_name: eduverify-celery-worker
    command: celery -A main.celery worker --loglevel=info --concurrency=4
    environment:
      - DATABASE_URL=postgresql://postgres:password@postgres:5432/ia2good
      - CELERY_BROKER_URL=redis://redis:6379/0
      - CELERY_RESULT_BACKEND=redis://redis:6379/1
    env_file:
      - ./microservices/eduverify/.env
    depends_on:
      - postgres
      - redis
    restart: unless-stopped

  postgres:
    image: postgres:14-alpine
    container_name: ia2good-postgres
    environment:
      - POSTGRES_DB=ia2good
      - POSTGRES_USER=postgres
      - POSTGRES_PASSWORD=password
    volumes:
      - postgres-data:/var/lib/postgresql/data
      - ./database/migrations:/docker-entrypoint-initdb.d
    ports:
      - "5432:5432"
    restart: unless-stopped

  redis:
    image: redis:7-alpine
    container_name: ia2good-redis
    ports:
      - "6379:6379"
    restart: unless-stopped

volumes:
  postgres-data:
```

Deploy with Docker Compose:
```bash
docker-compose -f docker-compose.guardian-eduverify.yml up -d
```

---

## ☸️ Kubernetes Deployment

### Guardian-Agent Deployment

```yaml
# k8s/guardian-deployment.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: guardian-agent
  namespace: ia2good
spec:
  replicas: 3
  selector:
    matchLabels:
      app: guardian-agent
  template:
    metadata:
      labels:
        app: guardian-agent
    spec:
      containers:
      - name: guardian-agent
        image: ia2good/guardian-agent:latest
        ports:
        - containerPort: 8001
        env:
        - name: DATABASE_URL
          valueFrom:
            secretKeyRef:
              name: ia2good-secrets
              key: database-url
        resources:
          requests:
            memory: "512Mi"
            cpu: "500m"
          limits:
            memory: "2Gi"
            cpu: "2000m"
        livenessProbe:
          httpGet:
            path: /health
            port: 8001
          initialDelaySeconds: 30
          periodSeconds: 10
        readinessProbe:
          httpGet:
            path: /health
            port: 8001
          initialDelaySeconds: 10
          periodSeconds: 5
---
apiVersion: v1
kind: Service
metadata:
  name: guardian-agent
  namespace: ia2good
spec:
  type: ClusterIP
  ports:
  - port: 8001
    targetPort: 8001
  selector:
    app: guardian-agent
```

### EduVerify Deployment

```yaml
# k8s/eduverify-deployment.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: eduverify
  namespace: ia2good
spec:
  replicas: 3
  selector:
    matchLabels:
      app: eduverify
  template:
    metadata:
      labels:
        app: eduverify
    spec:
      containers:
      - name: eduverify
        image: ia2good/eduverify:latest
        ports:
        - containerPort: 8002
        env:
        - name: DATABASE_URL
          valueFrom:
            secretKeyRef:
              name: ia2good-secrets
              key: database-url
        resources:
          requests:
            memory: "1Gi"
            cpu: "1000m"
          limits:
            memory: "4Gi"
            cpu: "4000m"
        livenessProbe:
          httpGet:
            path: /health
            port: 8002
          initialDelaySeconds: 30
          periodSeconds: 10
        readinessProbe:
          httpGet:
            path: /health
            port: 8002
          initialDelaySeconds: 10
          periodSeconds: 5
---
apiVersion: v1
kind: Service
metadata:
  name: eduverify
  namespace: ia2good
spec:
  type: ClusterIP
  ports:
  - port: 8002
    targetPort: 8002
  selector:
    app: eduverify
```

Deploy to Kubernetes:
```bash
kubectl apply -f k8s/guardian-deployment.yaml
kubectl apply -f k8s/eduverify-deployment.yaml
```

---

## 🔧 Post-Deployment Verification

### Guardian-Agent Tests

```bash
# Test SOS trigger
curl -X POST http://localhost:8001/guardian/sos/trigger \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "location": {"lat": 48.8566, "lon": 2.3522},
    "trigger_type": "manual"
  }'

# Test hazard detection
curl -X POST http://localhost:8001/guardian/hazards/detect \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -F "audio=@test_audio.wav"

# Test speech-to-text
curl -X POST http://localhost:8001/guardian/communication/speech-to-text \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -F "audio=@test_speech.wav"
```

### EduVerify Tests

```bash
# Test content upload
curl -X POST http://localhost:8002/eduverify/content/upload \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -F "title=Test Content" \
  -F "content_type=text" \
  -F "text=This is a test educational content."

# Test quiz generation
curl -X POST http://localhost:8002/eduverify/quizzes/generate \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "content_id": "content-uuid",
    "num_questions": 10,
    "difficulty": "medium"
  }'

# Test fact-checking
curl -X POST http://localhost:8002/eduverify/fact-check \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "claim": "The Earth orbits the Sun."
  }'
```

---

## 📊 Monitoring & Logging

### Prometheus Metrics
- Both services expose `/metrics` endpoint
- Monitor key metrics:
  - Request rate and latency
  - Error rates
  - Database connection pool
  - Queue sizes (for async tasks)

### Logging
- Structured JSON logs
- Log levels: DEBUG, INFO, WARNING, ERROR, CRITICAL
- Integrate with ELK stack or CloudWatch

### Alerting
- Set up alerts for:
  - High error rates (>5%)
  - Slow response times (>1s p95)
  - Database connection issues
  - High memory usage (>80%)

---

## 🔒 Security Checklist

- [ ] HTTPS enabled (SSL/TLS certificates)
- [ ] JWT authentication configured
- [ ] Rate limiting enabled
- [ ] CORS properly configured
- [ ] Secrets stored in secure vault (not in .env files)
- [ ] Database credentials rotated regularly
- [ ] API keys encrypted at rest
- [ ] Input validation on all endpoints
- [ ] SQL injection protection (using ORMs)
- [ ] XSS protection
- [ ] CSRF tokens for state-changing operations
- [ ] Security headers configured (HSTS, CSP, etc.)
- [ ] Regular security audits scheduled

---

## 🎯 Performance Tuning

### Guardian-Agent
- Optimize audio chunk size for hazard detection
- Cache ML model predictions
- Use connection pooling for database
- Enable Redis caching for frequently accessed data

### EduVerify
- Use Celery for long-running tasks (quiz generation, PDF processing)
- Cache LLM responses for identical inputs
- Optimize database queries with proper indexes
- Use CDN for static content serving

---

## 📝 Rollback Procedures

If issues arise after deployment:

### Quick Rollback
```bash
# Docker
docker-compose -f docker-compose.guardian-eduverify.yml down
docker-compose -f docker-compose.guardian-eduverify.yml up -d --force-recreate

# Kubernetes
kubectl rollout undo deployment/guardian-agent -n ia2good
kubectl rollout undo deployment/eduverify -n ia2good
```

### Database Rollback
```bash
# Restore from backup
psql -U postgres ia2good < backup_YYYYMMDD.sql
```

---

## ✅ Production Deployment Final Checklist

- [ ] All environment variables configured
- [ ] Database migrations applied successfully
- [ ] Tests passing (>80% coverage)
- [ ] Health checks responding
- [ ] Monitoring configured
- [ ] Logging configured
- [ ] Alerting configured
- [ ] Security checklist completed
- [ ] Performance tuning applied
- [ ] Backup strategy in place
- [ ] Rollback procedure tested
- [ ] Documentation updated
- [ ] Team trained on new features
- [ ] Load testing completed
- [ ] Disaster recovery plan documented

---

## 🎉 Deployment Complete!

Your Guardian and EduVerify modules are now deployed and ready for production use.

**Support**: support@ia2good.com  
**Documentation**: https://docs.ia2good.com  
**Status Page**: https://status.ia2good.com
