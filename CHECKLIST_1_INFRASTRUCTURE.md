# ✅ CHECKLIST 1: INFRASTRUCTURE PARTAGÉE & BASE
## Pour l'Intégration des 4 Modules dans iacherie

> **Prérequis**: Infrastructure iacherie existante  
> **Objectif**: Créer les services communs réutilisables par tous les modules

---

## 📋 PHASE 1: SETUP PROJET & ARCHITECTURE 

### 🏗️ Structure de Base

- [ ] **1.1 Créer l'arborescence du projet**
```
ia2good-platform/
├── .github/
│   └── workflows/
│       ├── ci-backend.yml
│       ├── ci-frontend.yml
│       ├── deploy-staging.yml
│       └── deploy-production.yml
├── microservices/
│   ├── shared/
│   │   ├── __init__.py
│   │   ├── database.py
│   │   ├── models/
│   │   │   ├── __init__.py
│   │   │   ├── base.py
│   │   │   └── user.py
│   │   ├── middleware/
│   │   │   ├── __init__.py
│   │   │   ├── auth.py
│   │   │   ├── cors.py
│   │   │   └── logging.py
│   │   └── utils/
│   │       ├── __init__.py
│   │       ├── validators.py
│   │       └── helpers.py
│   ├── ia2good/
│   ├── guardian-agent/
│   ├── eduverify/
│   └── medcare-ai/
├── shared-services/
│   ├── authentication/
│   │   ├── __init__.py
│   │   ├── oauth2.py
│   │   ├── jwt_handler.py
│   │   ├── mfa.py
│   │   └── rbac.py
│   ├── notifications/
│   │   ├── __init__.py
│   │   ├── push_service.py
│   │   ├── sms_service.py
│   │   ├── email_service.py
│   │   └── websocket_service.py
│   ├── file-storage/
│   │   ├── __init__.py
│   │   ├── s3_handler.py
│   │   ├── file_validator.py
│   │   └── virus_scanner.py
│   ├── ai-orchestration/
│   │   ├── __init__.py
│   │   ├── llm_router.py
│   │   ├── model_cache.py
│   │   └── fallback_handler.py
│   └── analytics/
│       ├── __init__.py
│       ├── event_collector.py
│       ├── metrics_aggregator.py
│       └── dashboard_api.py
├── frontend/
│   ├── app/
│   │   ├── layout.tsx
│   │   ├── page.tsx
│   │   ├── ia2good/
│   │   ├── guardian/
│   │   ├── edu/
│   │   └── medcare/
│   ├── components/
│   │   ├── shared/
│   │   └── ui/
│   └── lib/
│       ├── api/
│       ├── hooks/
│       └── utils/
├── infrastructure/
│   ├── docker/
│   │   ├── Dockerfile.backend
│   │   ├── Dockerfile.frontend
│   │   └── docker-compose.yml
│   ├── kubernetes/
│   │   ├── namespaces/
│   │   ├── deployments/
│   │   ├── services/
│   │   ├── ingress/
│   │   └── configmaps/
│   └── terraform/
│       ├── main.tf
│       ├── variables.tf
│       └── outputs.tf
├── database/
│   ├── migrations/
│   │   └── alembic/
│   │       ├── versions/
│   │       └── env.py
│   └── seeds/
│       ├── users.sql
│       └── test_data.sql
├── tests/
│   ├── unit/
│   ├── integration/
│   └── e2e/
├── docs/
│   ├── architecture/
│   ├── api/
│   └── guides/
├── scripts/
│   ├── setup.sh
│   ├── seed_data.py
│   └── deploy.sh
├── .env.example
├── .gitignore
├── requirements.txt
├── package.json
└── README.md
```

- [ ] **1.2 Initialiser Git & GitHub**
  - [ ] `git init`
  - [ ] Créer repository GitHub "ia2good-platform"
  - [ ] Ajouter remote origin
  - [ ] Créer branches: `main`, `develop`, `staging`
  - [ ] Configurer branch protection rules
  - [ ] Ajouter .gitignore (Python, Node, env files)

- [ ] **1.3 Configuration Environnement**
  - [ ] Créer `.env.example` avec toutes les variables
  - [ ] Documenter chaque variable (commentaires)
  - [ ] Créer `.env.development`
  - [ ] Créer `.env.staging`
  - [ ] Créer `.env.production`
  - [ ] Ajouter `.env*` au .gitignore

### 📄 Variables d'Environnement (.env)

- [ ] **1.4 Définir Variables Globales**
```bash
# Application
APP_NAME=IA2GOOD
APP_VERSION=2.0.0
ENVIRONMENT=development  # development, staging, production
DEBUG=true

# Database (Compatible iacherie)
DATABASE_URL=postgresql://ia2good:password@localhost:5432/ia2good
DB_POOL_SIZE=20
DB_MAX_OVERFLOW=10
DB_ECHO=false

# Redis (Cache & Queues)
REDIS_URL=redis://localhost:6379/0
REDIS_CACHE_TTL=300

# Object Storage (S3/MinIO)
S3_ENDPOINT=http://localhost:9000
S3_ACCESS_KEY=minioadmin
S3_SECRET_KEY=minioadmin
S3_BUCKET_NAME=ia2good-files
S3_REGION=eu-west-1

# API Keys & Secrets
SECRET_KEY=your-super-secret-key-change-in-production
JWT_ALGORITHM=HS256
JWT_ACCESS_TOKEN_EXPIRE_MINUTES=30
JWT_REFRESH_TOKEN_EXPIRE_DAYS=7

# AI Services
OPENAI_API_KEY=sk-...
ANTHROPIC_API_KEY=sk-ant-...
GOOGLE_AI_API_KEY=...

# External Services
MAPBOX_TOKEN=pk...
TWILIO_ACCOUNT_SID=AC...
TWILIO_AUTH_TOKEN=...
SENDGRID_API_KEY=SG...

# Monitoring
SENTRY_DSN=https://...
PROMETHEUS_PORT=9090
GRAFANA_PORT=3001

# Feature Flags
ENABLE_MODULE_IA2GOOD=true
ENABLE_MODULE_GUARDIAN=true
ENABLE_MODULE_EDUVERIFY=true
ENABLE_MODULE_MEDCARE=true
```

---

## 📋 PHASE 2: DATABASE & MODÈLES DE BASE 

### 🗄️ Setup PostgreSQL + PostGIS

- [ ] **2.1 Installation & Configuration**
  - [ ] Installer PostgreSQL 16
  - [ ] Activer extension PostGIS
  - [ ] Créer database `ia2good`
  - [ ] Créer user `ia2good` avec permissions
  - [ ] Configurer connection pooling (PgBouncer)

- [ ] **2.2 Extensions PostgreSQL**
```sql
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
CREATE EXTENSION IF NOT EXISTS "postgis";
CREATE EXTENSION IF NOT EXISTS "postgis_topology";
CREATE EXTENSION IF NOT EXISTS "pg_trgm";  -- Recherche texte
CREATE EXTENSION IF NOT EXISTS "unaccent";  -- Recherche sans accents
```

### 📊 Modèles Communs (Compatible iacherie)

- [ ] **2.3 Créer Table Users (partagée tous modules)**
```sql
CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    email VARCHAR(255) UNIQUE NOT NULL,
    phone VARCHAR(20),
    password_hash VARCHAR(255) NOT NULL,
    full_name VARCHAR(255) NOT NULL,
    avatar_url TEXT,
    bio TEXT,
    language VARCHAR(10) DEFAULT 'fr',
    timezone VARCHAR(50) DEFAULT 'UTC',
    status VARCHAR(20) DEFAULT 'active' CHECK (status IN ('active', 'suspended', 'deleted')),
    email_verified BOOLEAN DEFAULT false,
    phone_verified BOOLEAN DEFAULT false,
    terms_accepted BOOLEAN DEFAULT false,
    terms_accepted_at TIMESTAMP,
    last_login_at TIMESTAMP,
    login_count INTEGER DEFAULT 0,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW(),
    deleted_at TIMESTAMP
);

CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_users_phone ON users(phone);
CREATE INDEX idx_users_status ON users(status);
CREATE INDEX idx_users_created_at ON users(created_at DESC);

-- Trigger auto-update updated_at
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ language 'plpgsql';

CREATE TRIGGER update_users_updated_at BEFORE UPDATE ON users
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();
```

- [ ] **2.4 Créer Table User_Roles (RBAC Multi-Modules)**
```sql
CREATE TABLE user_roles (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    module VARCHAR(50) NOT NULL,  -- ia2good, guardian, eduverify, medcare
    role VARCHAR(50) NOT NULL,    -- admin, volunteer, patient, doctor, student
    permissions JSONB DEFAULT '{}',  -- Permissions spécifiques
    granted_by UUID REFERENCES users(id),
    granted_at TIMESTAMP DEFAULT NOW(),
    expires_at TIMESTAMP,
    UNIQUE(user_id, module, role)
);

CREATE INDEX idx_user_roles_user_id ON user_roles(user_id);
CREATE INDEX idx_user_roles_module ON user_roles(module);
CREATE INDEX idx_user_roles_role ON user_roles(role);
```

- [ ] **2.5 Créer Table Notifications (Multi-Canal)**
```sql
CREATE TABLE notifications (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    type VARCHAR(50) NOT NULL,     -- push, sms, email, in_app
    channel VARCHAR(50) NOT NULL,  -- ia2good, guardian, eduverify, medcare
    priority VARCHAR(20) DEFAULT 'normal',  -- low, normal, high, urgent
    title VARCHAR(255) NOT NULL,
    message TEXT NOT NULL,
    data JSONB DEFAULT '{}',
    action_url TEXT,
    read BOOLEAN DEFAULT false,
    read_at TIMESTAMP,
    sent BOOLEAN DEFAULT false,
    sent_at TIMESTAMP,
    delivery_status VARCHAR(20),  -- pending, sent, delivered, failed
    error_message TEXT,
    expires_at TIMESTAMP,
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_notifications_user_id ON notifications(user_id);
CREATE INDEX idx_notifications_read ON notifications(read);
CREATE INDEX idx_notifications_created_at ON notifications(created_at DESC);
CREATE INDEX idx_notifications_channel ON notifications(channel);
```

- [ ] **2.6 Créer Table Files (Storage Multi-Modules)**
```sql
CREATE TABLE files (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID REFERENCES users(id) ON DELETE SET NULL,
    module VARCHAR(50) NOT NULL,
    filename VARCHAR(255) NOT NULL,
    original_filename VARCHAR(255),
    file_type VARCHAR(50),
    mime_type VARCHAR(100),
    file_size BIGINT,
    storage_path TEXT NOT NULL,
    storage_provider VARCHAR(20) DEFAULT 's3',  -- s3, local, gcs
    bucket_name VARCHAR(100),
    public_url TEXT,
    thumbnail_url TEXT,
    virus_scanned BOOLEAN DEFAULT false,
    virus_scan_result VARCHAR(20),  -- clean, infected, unknown
    metadata JSONB DEFAULT '{}',
    created_at TIMESTAMP DEFAULT NOW(),
    deleted_at TIMESTAMP
);

CREATE INDEX idx_files_user_id ON files(user_id);
CREATE INDEX idx_files_module ON files(module);
CREATE INDEX idx_files_created_at ON files(created_at DESC);
```

- [ ] **2.7 Créer Table Activity_Logs (Audit Trail)**
```sql
CREATE TABLE activity_logs (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID REFERENCES users(id) ON DELETE SET NULL,
    module VARCHAR(50) NOT NULL,
    action VARCHAR(100) NOT NULL,
    entity_type VARCHAR(50),
    entity_id UUID,
    details JSONB DEFAULT '{}',
    ip_address INET,
    user_agent TEXT,
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_activity_logs_user_id ON activity_logs(user_id);
CREATE INDEX idx_activity_logs_module ON activity_logs(module);
CREATE INDEX idx_activity_logs_created_at ON activity_logs(created_at DESC);
CREATE INDEX idx_activity_logs_entity ON activity_logs(entity_type, entity_id);
```

- [ ] **2.8 Setup Alembic (Migrations)**
  - [ ] `pip install alembic`
  - [ ] `alembic init alembic`
  - [ ] Configurer `alembic.ini`
  - [ ] Créer migration initiale
  - [ ] Tester migration up/down

---

## 📋 PHASE 3: AUTHENTICATION SERVICE 

### 🔐 OAuth2 + JWT Implementation

- [ ] **3.1 Backend Authentication**
  - [ ] Installer dépendances
```bash
pip install python-jose[cryptography]
pip install passlib[bcrypt]
pip install python-multipart
```

- [ ] **3.2 Créer Service Auth (`shared-services/authentication/`)**
  - [ ] `oauth2.py` - OAuth2 scheme configuration
  - [ ] `jwt_handler.py` - Token generation/validation
  - [ ] `password.py` - Password hashing/verification
  - [ ] `dependencies.py` - FastAPI dependencies

- [ ] **3.3 Endpoints Authentification**
```python
# Routes à implémenter
POST   /api/v1/auth/register          # Inscription
POST   /api/v1/auth/login             # Connexion
POST   /api/v1/auth/refresh           # Refresh token
POST   /api/v1/auth/logout            # Déconnexion
POST   /api/v1/auth/forgot-password   # Mot de passe oublié
POST   /api/v1/auth/reset-password    # Reset mot de passe
GET    /api/v1/auth/me                # Profil utilisateur
PUT    /api/v1/auth/me                # Mettre à jour profil
POST   /api/v1/auth/verify-email      # Vérifier email
POST   /api/v1/auth/verify-phone      # Vérifier téléphone
```

- [ ] **3.4 Multi-Factor Authentication (2FA)**
  - [ ] Installer `pyotp` pour TOTP
  - [ ] Endpoint `/auth/2fa/enable`
  - [ ] Endpoint `/auth/2fa/verify`
  - [ ] Endpoint `/auth/2fa/disable`
  - [ ] Générer QR code pour apps (Google Authenticator)
  - [ ] Backup codes génération

- [ ] **3.5 Social Login (Google, Facebook)**
  - [ ] Installer `authlib`
  - [ ] Configurer OAuth Google
  - [ ] Configurer OAuth Facebook
  - [ ] Endpoint `/auth/google/login`
  - [ ] Endpoint `/auth/facebook/login`
  - [ ] Callback handlers

- [ ] **3.6 Role-Based Access Control (RBAC)**
  - [ ] Créer décorateurs permissions
  - [ ] `@require_role("admin")`
  - [ ] `@require_module_access("ia2good")`
  - [ ] `@require_permission("cases:write")`
  - [ ] Middleware vérification permissions

### 🔒 Sécurité

- [ ] **3.7 Mesures Sécurité**
  - [ ] Rate limiting (10 tentatives/15min)
  - [ ] Account lockout après 5 échecs
  - [ ] Password strength validation
  - [ ] Email confirmation obligatoire
  - [ ] Session management (Redis)
  - [ ] CSRF protection
  - [ ] XSS prevention

- [ ] **3.8 Tests Authentication**
  - [ ] Tests unitaires (>95% coverage)
  - [ ] Tests registration flow
  - [ ] Tests login flow
  - [ ] Tests token refresh
  - [ ] Tests password reset
  - [ ] Tests 2FA
  - [ ] Tests RBAC

---

## 📋 PHASE 4: NOTIFICATION SERVICE 

### 📬 Service Multi-Canal

- [ ] **4.1 Backend Notifications (`shared-services/notifications/`)**

- [ ] **4.2 Push Notifications (Firebase Cloud Messaging)**
  - [ ] Setup Firebase project
  - [ ] Installer `firebase-admin`
  - [ ] Configurer credentials
  - [ ] Fonction `send_push_notification()`
  - [ ] Gestion device tokens
  - [ ] Topics/subscriptions

- [ ] **4.3 SMS Notifications (Twilio)**
  - [ ] Créer compte Twilio
  - [ ] Installer `twilio`
  - [ ] Configurer credentials
  - [ ] Fonction `send_sms()`
  - [ ] Templates SMS
  - [ ] Vérification numéros

- [ ] **4.4 Email Notifications (SendGrid)**
  - [ ] Créer compte SendGrid
  - [ ] Installer `sendgrid`
  - [ ] Configurer API key
  - [ ] Fonction `send_email()`
  - [ ] Templates HTML emails
  - [ ] Email tracking (opens, clicks)

- [ ] **4.5 In-App Notifications (WebSocket)**
  - [ ] Setup WebSocket server (FastAPI)
  - [ ] Connection management
  - [ ] Room-based broadcasting
  - [ ] Fonction `send_in_app_notification()`
  - [ ] Persistence dans database

- [ ] **4.6 Unified Notification API**
```python
# API à créer
POST   /api/v1/notifications/send          # Envoyer notification
GET    /api/v1/notifications                # Liste notifications user
GET    /api/v1/notifications/{id}           # Détails notification
PUT    /api/v1/notifications/{id}/read      # Marquer comme lu
DELETE /api/v1/notifications/{id}           # Supprimer notification
PUT    /api/v1/notifications/read-all       # Tout marquer comme lu
GET    /api/v1/notifications/preferences    # Préférences user
PUT    /api/v1/notifications/preferences    # Mettre à jour préférences
```

- [ ] **4.7 Préférences Utilisateur**
```sql
CREATE TABLE notification_preferences (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    channel VARCHAR(50) NOT NULL,  -- ia2good, guardian, eduverify, medcare
    push_enabled BOOLEAN DEFAULT true,
    sms_enabled BOOLEAN DEFAULT false,
    email_enabled BOOLEAN DEFAULT true,
    in_app_enabled BOOLEAN DEFAULT true,
    frequency VARCHAR(20) DEFAULT 'instant',  -- instant, digest_hourly, digest_daily
    quiet_hours_start TIME,
    quiet_hours_end TIME,
    updated_at TIMESTAMP DEFAULT NOW(),
    UNIQUE(user_id, channel)
);
```

- [ ] **4.8 Tests Notifications**
  - [ ] Tests unitaires chaque canal
  - [ ] Tests integration multi-canal
  - [ ] Tests delivery status
  - [ ] Tests préférences
  - [ ] Tests rate limiting
  - [ ] Tests quiet hours

---

## 📋 PHASE 5: FILE STORAGE SERVICE 

### 📁 S3-Compatible Storage

- [ ] **5.1 Setup MinIO/AWS S3**
  - [ ] Installation MinIO (dev)
  - [ ] Configuration buckets
  - [ ] Policies d'accès
  - [ ] CORS configuration
  - [ ] CDN configuration (si AWS)

- [ ] **5.2 Backend Storage Service**
  - [ ] Installer `boto3` (AWS SDK)
  - [ ] Configurer S3 client
  - [ ] Fonction `upload_file()`
  - [ ] Fonction `download_file()`
  - [ ] Fonction `delete_file()`
  - [ ] Fonction `generate_presigned_url()`

- [ ] **5.3 File Upload API**
```python
# Endpoints à créer
POST   /api/v1/files/upload           # Upload fichier
GET    /api/v1/files/{id}             # Télécharger fichier
DELETE /api/v1/files/{id}             # Supprimer fichier
GET    /api/v1/files/{id}/url         # Obtenir URL temporaire
POST   /api/v1/files/upload-multiple  # Upload multiple fichiers
```

- [ ] **5.4 Validation Fichiers**
  - [ ] Type MIME validation
  - [ ] Taille max validation (config par module)
  - [ ] Filename sanitization
  - [ ] Extension whitelist
  - [ ] Image dimensions validation

- [ ] **5.5 Virus Scanning (ClamAV)**
  - [ ] Setup ClamAV
  - [ ] Installer `pyclamd`
  - [ ] Scan automatique upload
  - [ ] Quarantaine fichiers infectés
  - [ ] Notifications admin

- [ ] **5.6 Image Processing**
  - [ ] Installer `Pillow`
  - [ ] Thumbnail generation
  - [ ] Image resizing
  - [ ] Format conversion (WebP)
  - [ ] EXIF data removal

- [ ] **5.7 Tests File Storage**
  - [ ] Tests upload/download
  - [ ] Tests validation
  - [ ] Tests virus scan
  - [ ] Tests presigned URLs
  - [ ] Tests concurrent uploads

---

## 📋 PHASE 6: AI ORCHESTRATION 

### 🤖 LLM Router & Cache

- [ ] **6.1 Backend AI Service (`shared-services/ai-orchestration/`)**

- [ ] **6.2 LLM Router**
  - [ ] Configuration multi-providers
```python
AI_PROVIDERS = {
    "openai": {"model": "gpt-4", "priority": 1},
    "anthropic": {"model": "claude-3-opus", "priority": 2},
    "google": {"model": "gemini-pro", "priority": 3}
}
```
  - [ ] Fonction `route_request()`
  - [ ] Load balancing
  - [ ] Fallback logic
  - [ ] Cost tracking par provider

- [ ] **6.3 Model Cache (Redis)**
  - [ ] Cache réponses LLM (TTL configurable)
  - [ ] Hash requêtes similaires
  - [ ] Invalidation cache
  - [ ] Statistiques cache (hit rate)

- [ ] **6.4 API Key Management**
  - [ ] Rotation automatique keys
  - [ ] Rate limit monitoring
  - [ ] Cost alerts
  - [ ] Usage quotas par module

- [ ] **6.5 Prompt Templates**
```python
PROMPT_TEMPLATES = {
    "ia2good_classify": "...",
    "guardian_hazard": "...",
    "eduverify_quiz": "...",
    "medcare_diagnosis": "..."
}
```
  - [ ] Template management
  - [ ] Version control
  - [ ] A/B testing prompts

- [ ] **6.6 AI API Unified**
```python
# API à créer
POST   /api/v1/ai/completion          # Completion générique
POST   /api/v1/ai/chat                # Chat completion
POST   /api/v1/ai/embedding           # Génération embeddings
POST   /api/v1/ai/moderate            # Content moderation
GET    /api/v1/ai/usage               # Statistiques usage
```

- [ ] **6.7 Tests AI Orchestration**
  - [ ] Tests routing
  - [ ] Tests fallback
  - [ ] Tests cache
  - [ ] Tests cost tracking
  - [ ] Mock providers (tests)

---

## 📋 PHASE 7: ANALYTICS & MONITORING 

### 📊 Analytics Backend

- [ ] **7.1 Event Collection**
  - [ ] Table `analytics_events`
```sql
CREATE TABLE analytics_events (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID REFERENCES users(id),
    session_id UUID,
    module VARCHAR(50) NOT NULL,
    event_type VARCHAR(100) NOT NULL,
    event_name VARCHAR(100) NOT NULL,
    properties JSONB DEFAULT '{}',
    timestamp TIMESTAMP DEFAULT NOW(),
    ip_address INET,
    user_agent TEXT,
    referrer TEXT,
    page_url TEXT
);

CREATE INDEX idx_analytics_events_user_id ON analytics_events(user_id);
CREATE INDEX idx_analytics_events_module ON analytics_events(module);
CREATE INDEX idx_analytics_events_timestamp ON analytics_events(timestamp DESC);
CREATE INDEX idx_analytics_events_type ON analytics_events(event_type, event_name);
```

- [ ] **7.2 Metrics Aggregation**
  - [ ] Daily aggregation job (Celery)
  - [ ] Table `analytics_metrics_daily`
  - [ ] KPIs calculation
  - [ ] Retention calculation
  - [ ] Funnel analysis

- [ ] **7.3 Analytics API**
```python
# Endpoints à créer
GET    /api/v1/analytics/overview           # Vue d'ensemble
GET    /api/v1/analytics/users              # Métriques utilisateurs
GET    /api/v1/analytics/engagement         # Engagement
GET    /api/v1/analytics/retention          # Rétention
GET    /api/v1/analytics/funnel             # Entonnoir conversion
POST   /api/v1/analytics/track              # Tracker événement
POST   /api/v1/analytics/export             # Export données
```

### 🔍 Monitoring Stack

- [ ] **7.4 Prometheus Setup**
  - [ ] Installation Prometheus
  - [ ] Configuration `prometheus.yml`
  - [ ] Scrape configs pour tous services
  - [ ] Alerting rules
  - [ ] Service discovery

- [ ] **7.5 Grafana Dashboards**
  - [ ] Installation Grafana
  - [ ] Connexion Prometheus datasource
  - [ ] Dashboard "System Overview"
  - [ ] Dashboard "API Performance"
  - [ ] Dashboard "Database Metrics"
  - [ ] Dashboard "User Activity"
  - [ ] Dashboard par module

- [ ] **7.6 Sentry Error Tracking**
  - [ ] Créer projet Sentry
  - [ ] Installer `sentry-sdk`
  - [ ] Configurer backend
  - [ ] Configurer frontend
  - [ ] Custom error tags
  - [ ] Release tracking

- [ ] **7.7 ELK Stack (Logs)**
  - [ ] Setup Elasticsearch
  - [ ] Setup Logstash
  - [ ] Setup Kibana
  - [ ] Log format standardization
  - [ ] Log rotation policy

- [ ] **7.8 Health Checks**
```python
# Endpoints à créer
GET    /health                    # Health simple
GET    /health/detailed           # Health détaillé (DB, Redis, S3)
GET    /metrics                   # Prometheus metrics
GET    /ready                     # Readiness probe (K8s)
GET    /live                      # Liveness probe (K8s)
```

---

## 📋 PHASE 8: INFRASTRUCTURE AS CODE 

### 🐳 Docker & Docker Compose

- [ ] **8.1 Dockerfile Backend**
```dockerfile
# Créer Dockerfile.backend multi-stage
FROM python:3.11-slim as builder
# ... build stage

FROM python:3.11-slim
# ... runtime stage
```
  - [ ] Optimisation layers
  - [ ] Multi-stage build
  - [ ] Security best practices
  - [ ] Health checks

- [ ] **8.2 Dockerfile Frontend**
```dockerfile
# Créer Dockerfile.frontend
FROM node:18-alpine as builder
# ... build stage

FROM node:18-alpine
# ... runtime stage
```

- [ ] **8.3 Docker Compose**
```yaml
# docker-compose.yml complet
version: '3.8'
services:
  postgres:
  redis:
  minio:
  mailhog:
  celery-worker:
  ia2good-api:
  guardian-api:
  eduverify-api:
  medcare-api:
  frontend:
  kong:
  prometheus:
  grafana:
```
  - [ ] Tous les services
  - [ ] Networks configuration
  - [ ] Volumes configuration
  - [ ] Environment variables
  - [ ] Health checks

### ☸️ Kubernetes Manifests

- [ ] **8.4 Namespaces**
```yaml
# kubernetes/namespaces/
- ia2good-prod.yaml
- ia2good-staging.yaml
- shared-services.yaml
```

- [ ] **8.5 ConfigMaps & Secrets**
```yaml
# kubernetes/configmaps/
- shared-config.yaml
- ia2good-config.yaml
- guardian-config.yaml
- eduverify-config.yaml
- medcare-config.yaml

# kubernetes/secrets/
- database-secret.yaml
- api-keys-secret.yaml
- s3-credentials-secret.yaml
```

- [ ] **8.6 Deployments**
```yaml
# kubernetes/deployments/
- postgres.yaml
- redis.yaml
- minio.yaml
- ia2good-api.yaml
- guardian-api.yaml
- eduverify-api.yaml
- medcare-api.yaml
- frontend.yaml
```
  - [ ] Resources limits
  - [ ] Replicas configuration
  - [ ] Rolling update strategy
  - [ ] Health checks
  - [ ] Environment variables

- [ ] **8.7 Services & Ingress**
```yaml
# kubernetes/services/
- postgres-service.yaml
- redis-service.yaml
- api-services.yaml
- frontend-service.yaml

# kubernetes/ingress/
- ingress-rules.yaml
```
  - [ ] LoadBalancer configuration
  - [ ] SSL/TLS termination
  - [ ] Routing rules
  - [ ] Rate limiting

- [ ] **8.8 PersistentVolumeClaims**
```yaml
# kubernetes/volumes/
- postgres-pvc.yaml
- redis-pvc.yaml
- minio-pvc.yaml
```

### 🏗️ Terraform (Infrastructure Cloud)

- [ ] **8.9 Terraform Configuration**
```hcl
# infrastructure/terraform/
- main.tf           # Configuration principale
- variables.tf      # Variables
- outputs.tf        # Outputs
- providers.tf      # Providers (AWS/GCP/Azure)
- vpc.tf           # Network configuration
- kubernetes.tf    # K8s cluster
- database.tf      # Managed database
- storage.tf       # S3/GCS buckets
```

---

## 📋 PHASE 9: CI/CD PIPELINES 

### 🔄 GitHub Actions

- [ ] **9.1 CI Backend**
```yaml
# .github/workflows/ci-backend.yml
name: Backend CI
on: [push, pull_request]
jobs:
  test:
    - Lint (flake8, black)
    - Type check (mypy)
    - Unit tests
    - Integration tests
    - Coverage report
  build:
    - Build Docker image
    - Push to registry
```

- [ ] **9.2 CI Frontend**
```yaml
# .github/workflows/ci-frontend.yml
name: Frontend CI
on: [push, pull_request]
jobs:
  test:
    - Lint (ESLint)
    - Type check (TypeScript)
    - Unit tests (Jest)
    - E2E tests (Playwright)
  build:
    - Build Next.js
    - Build Docker image
```

- [ ] **9.3 Deploy Staging**
```yaml
# .github/workflows/deploy-staging.yml
name: Deploy Staging
on:
  push:
    branches: [develop]
jobs:
  deploy:
    - Build images
    - Push to registry
    - Deploy to K8s staging
    - Run smoke tests
    - Notify team
```

- [ ] **9.4 Deploy Production**
```yaml
# .github/workflows/deploy-production.yml
name: Deploy Production
on:
  push:
    branches: [main]
jobs:
  deploy:
    - Build images
    - Push to registry
    - Deploy to K8s prod (blue-green)
    - Health checks
    - Rollback if needed
    - Notify team
```

---

## 📋 PHASE 10: DOCUMENTATION 

### 📚 Documentation Technique

- [ ] **10.1 Architecture Docs**
  - [ ] System overview diagram
  - [ ] Database schema diagram (draw.io)
  - [ ] API architecture diagram
  - [ ] Deployment architecture
  - [ ] Security architecture

- [ ] **10.2 API Documentation**
  - [ ] OpenAPI/Swagger complete
  - [ ] Exemples requêtes/réponses
  - [ ] Error codes documentation
  - [ ] Rate limiting docs
  - [ ] Authentication guide

- [ ] **10.3 Developer Guides**
  - [ ] Setup local development
  - [ ] Contribution guidelines
  - [ ] Code style guide
  - [ ] Testing guidelines
  - [ ] Deployment guide
  - [ ] Troubleshooting

- [ ] **10.4 README Principal**
```markdown
# README.md complet avec:
- Badges (build status, coverage)
- Quick start
- Features overview
- Tech stack
- Installation instructions
- Usage examples
- Contributing
- License
```

---

## ✅ CHECKLIST FINALE INFRASTRUCTURE

### Validation Complète

- [ ] **Tous les services démarrent** (`docker-compose up`)
- [ ] **Database migrations** s'appliquent correctement
- [ ] **Authentication** fonctionne (register, login, 2FA)
- [ ] **Notifications** s'envoient (push, SMS, email)
- [ ] **File upload** fonctionne (S3/MinIO)
- [ ] **AI API** répond correctement
- [ ] **Analytics** collecte les événements
- [ ] **Monitoring** affiche les métriques
- [ ] **CI/CD pipelines** passent au vert
- [ ] **Documentation** est complète
- [ ] **Tests** coverage >90%
- [ ] **Performance** response time <200ms
- [ ] **Security** scan sans vulnérabilités critiques

---

## 🎯 PRÊT POUR L'INTÉGRATION DES MODULES

Une fois cette checklist complète, vous aurez :
- ✅ Infrastructure solide et scalable
- ✅ Services partagés réutilisables
- ✅ Base de données structurée
- ✅ Authentication sécurisée
- ✅ Monitoring complet
- ✅ CI/CD automatisé
- ✅ Documentation complète

**→ Passer à CHECKLIST_2_MODULE_IA2GOOD.md**

---

**Durée totale**: 15 semaines  
**Effort**: ~3-4 développeurs  
**Prérequis suivant**: Tout doit être vert ✅ avant d'intégrer les modules
