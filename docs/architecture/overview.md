# IA2GOOD Platform Architecture

## Overview

IA2GOOD is a multi-module platform built with microservices architecture, designed to integrate humanitarian aid (IA2GOOD), accessibility assistance (Guardian), education verification (EduVerify), and healthcare (MedCare) modules.

## High-Level Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                      Frontend (Next.js)                      │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐      │
│  │ IA2GOOD  │ │ Guardian │ │EduVerify │ │ MedCare  │      │
│  └──────────┘ └──────────┘ └──────────┘ └──────────┘      │
└─────────────────────────────────────────────────────────────┘
                            │
                    ┌───────┴───────┐
                    │  API Gateway  │
                    │  (Kong/Nginx) │
                    └───────┬───────┘
                            │
        ┌───────────────────┼───────────────────┐
        │                   │                   │
┌───────┴────────┐  ┌───────┴────────┐  ┌──────┴──────┐
│  Microservices │  │ Shared Services │  │ Infrastructure│
├────────────────┤  ├────────────────┤  ├──────────────┤
│ • IA2GOOD API  │  │ • Authentication│  │ • PostgreSQL │
│ • Guardian API │  │ • Notifications │  │ • Redis      │
│ • EduVerify API│  │ • File Storage  │  │ • S3/MinIO   │
│ • MedCare API  │  │ • AI Orchestr.  │  │ • Monitoring │
└────────────────┘  │ • Analytics     │  └──────────────┘
                    └────────────────┘
```

## Technology Stack

### Backend
- **Language**: Python 3.11+
- **Framework**: FastAPI
- **Database**: PostgreSQL 15 + PostGIS
- **Cache**: Redis 7
- **Task Queue**: Celery
- **ORM**: SQLAlchemy 2.0

### Frontend
- **Framework**: Next.js 14
- **Language**: TypeScript
- **UI Library**: React 18
- **Styling**: Tailwind CSS + shadcn/ui
- **State Management**: React Context + SWR
- **Maps**: Mapbox GL JS

### AI/ML
- **Orchestration**: LangChain
- **LLM Providers**: OpenAI GPT-4, Anthropic Claude, Google Gemini
- **NLP**: Hugging Face Transformers
- **Medical AI**: BioBERT, ClinicalBERT

### Infrastructure
- **Containerization**: Docker
- **Orchestration**: Kubernetes
- **IaC**: Terraform
- **CI/CD**: GitHub Actions
- **Monitoring**: Prometheus + Grafana
- **Logging**: ELK Stack / CloudWatch
- **Error Tracking**: Sentry

## Microservices Architecture

### 1. IA2GOOD Module (Port 8001)
**Purpose**: Humanitarian aid and volunteer coordination

**Key Features**:
- Case management
- Volunteer matching
- Geolocation services
- Activity tracking
- Gamification

**Database Tables**:
- `ia2good_cases`
- `ia2good_volunteer_profiles`
- `ia2good_case_assignments`
- `ia2good_activity_log`
- `ia2good_achievements`

### 2. Guardian Module (Port 8002)
**Purpose**: Accessibility assistance for people with disabilities

**Key Features**:
- SOS alerts
- Hazard detection
- Audio/visual processing
- Real-time communication
- Emergency dispatch

**Database Tables**:
- `guardian_sos_alerts`
- `guardian_hazard_detections`
- `guardian_accessibility_profiles`
- `guardian_communications`

### 3. EduVerify Module (Port 8003)
**Purpose**: Educational content verification and quiz generation

**Key Features**:
- Fact checking
- Content verification
- Quiz generation
- Learning analytics

**Database Tables**:
- `eduverify_content`
- `eduverify_verifications`
- `eduverify_quizzes`
- `eduverify_student_progress`

### 4. MedCare Module (Port 8004)
**Purpose**: Healthcare management and telemedicine

**Key Features**:
- Patient records
- Appointment scheduling
- Telemedicine
- Prescription management

**Database Tables**:
- `medcare_patients`
- `medcare_appointments`
- `medcare_consultations`
- `medcare_prescriptions`

## Shared Services

### Authentication Service
- OAuth2 + JWT token management
- Multi-factor authentication (2FA)
- Role-based access control (RBAC)
- Social login (Google, Facebook)

**Endpoints**:
```
POST /api/v1/auth/register
POST /api/v1/auth/login
POST /api/v1/auth/refresh
POST /api/v1/auth/2fa/enable
GET  /api/v1/auth/me
```

### Notification Service
- Push notifications (FCM)
- SMS (Twilio)
- Email (SendGrid)
- WebSocket real-time updates

**Channels**:
- In-app notifications
- Email notifications
- SMS alerts
- Push notifications

### File Storage Service
- S3/MinIO integration
- File validation
- Virus scanning (ClamAV)
- Automatic cleanup

**Features**:
- Secure file upload
- Presigned URLs
- File type validation
- Size limits
- Virus scanning

### AI Orchestration Service
- Multi-provider routing (OpenAI, Anthropic, Google)
- Response caching
- Fallback handling
- Rate limiting

**Providers**:
- OpenAI (GPT-4, GPT-3.5)
- Anthropic (Claude)
- Google (Gemini)
- Local models (Llama, Mistral)

### Analytics Service
- Event tracking
- Metrics aggregation
- Dashboard API
- Real-time analytics

**Metrics**:
- User activity
- API performance
- Error rates
- Module usage

## Database Schema

### Core Tables (Shared)

#### Users
```sql
CREATE TABLE users (
    id UUID PRIMARY KEY,
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    full_name VARCHAR(255) NOT NULL,
    status VARCHAR(20) DEFAULT 'active',
    email_verified BOOLEAN DEFAULT false,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);
```

#### User Roles
```sql
CREATE TABLE user_roles (
    id UUID PRIMARY KEY,
    user_id UUID REFERENCES users(id),
    module VARCHAR(50) NOT NULL,
    role VARCHAR(50) NOT NULL,
    permissions JSONB DEFAULT '{}',
    granted_at TIMESTAMP DEFAULT NOW()
);
```

#### Notifications
```sql
CREATE TABLE notifications (
    id UUID PRIMARY KEY,
    user_id UUID REFERENCES users(id),
    type VARCHAR(50) NOT NULL,
    channel VARCHAR(50) NOT NULL,
    title VARCHAR(255) NOT NULL,
    message TEXT NOT NULL,
    read BOOLEAN DEFAULT false,
    created_at TIMESTAMP DEFAULT NOW()
);
```

## API Design

### RESTful Conventions
- **GET**: Retrieve resources
- **POST**: Create resources
- **PUT/PATCH**: Update resources
- **DELETE**: Delete resources

### Response Format
```json
{
  "success": true,
  "data": { ... },
  "message": "Operation successful",
  "timestamp": "2024-01-01T00:00:00Z"
}
```

### Error Format
```json
{
  "success": false,
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Invalid input data",
    "details": { ... }
  },
  "timestamp": "2024-01-01T00:00:00Z"
}
```

## Security

### Authentication Flow
1. User submits credentials
2. Server validates and generates JWT
3. JWT includes user ID, roles, permissions
4. Client stores JWT (httpOnly cookie or localStorage)
5. Client includes JWT in Authorization header
6. Server validates JWT for each request

### Authorization
- **RBAC**: Role-based access control
- **Permissions**: Granular permission system
- **Module Access**: Per-module access control

### Data Protection
- **Encryption at Rest**: Database encryption
- **Encryption in Transit**: TLS/SSL
- **Password Hashing**: bcrypt
- **API Rate Limiting**: Redis-based
- **CORS**: Configured allowed origins

## Performance

### Caching Strategy
- **Redis Cache**: Frequently accessed data
- **AI Response Cache**: LLM responses
- **CDN**: Static assets
- **Database Query Cache**: Materialized views

### Optimization
- **Connection Pooling**: PostgreSQL and Redis
- **Lazy Loading**: Frontend components
- **Code Splitting**: Module-based chunks
- **Image Optimization**: Next.js Image component
- **Database Indexing**: Strategic indexes

## Monitoring & Observability

### Metrics (Prometheus)
- Request rate
- Response time
- Error rate
- Resource usage

### Logging
- Structured JSON logging
- Log levels (DEBUG, INFO, WARNING, ERROR)
- Request/response logging
- Error stack traces

### Tracing
- Distributed tracing with OpenTelemetry
- Request flow tracking
- Performance bottleneck identification

### Alerting
- Critical error alerts
- Performance degradation alerts
- Resource usage alerts
- Uptime monitoring

## Scalability

### Horizontal Scaling
- Kubernetes auto-scaling (HPA)
- Load balancing
- Stateless design
- Session management with Redis

### Database Scaling
- Read replicas
- Connection pooling
- Query optimization
- Partitioning for large tables

### Caching
- Multi-level caching
- Cache invalidation strategies
- TTL-based expiration

## Disaster Recovery

### Backup Strategy
- Daily database backups
- Point-in-time recovery
- S3 versioning for files
- Configuration backups

### High Availability
- Multi-AZ deployment
- Database replication
- Redis cluster
- Load balancer redundancy

### Monitoring
- 24/7 uptime monitoring
- Health checks
- Automated failover
- Incident response procedures
