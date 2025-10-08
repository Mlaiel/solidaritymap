# IA2GOOD Platform - System Architecture Overview

## 📐 High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         CLIENT LAYER                             │
├─────────────────────────────────────────────────────────────────┤
│  Web App (Next.js)  │  Mobile App (React Native)  │  Admin Panel│
└───────────────┬─────────────────────────────────────────────────┘
                │
                ▼
┌─────────────────────────────────────────────────────────────────┐
│                      API GATEWAY LAYER                           │
├─────────────────────────────────────────────────────────────────┤
│  Kong/Traefik Gateway  │  Authentication  │  Rate Limiting      │
│  SSL/TLS Termination   │  Load Balancing  │  Request Routing    │
└───────────────┬─────────────────────────────────────────────────┘
                │
                ▼
┌─────────────────────────────────────────────────────────────────┐
│                   MICROSERVICES LAYER                            │
├────────────────┬────────────────┬────────────────┬──────────────┤
│   IA2GOOD API  │  Guardian API  │ EduVerify API  │ MedCare API  │
│   Port: 8001   │  Port: 8002    │  Port: 8003    │  Port: 8004  │
│                │                │                │              │
│  Solidarity    │  Security &    │  Document      │  Healthcare  │
│  Cases &       │  Patrol        │  Verification  │  Consultation│
│  Volunteers    │  Management    │  & Education   │  & Diagnosis │
└────────────────┴────────────────┴────────────────┴──────────────┘
                │
                ▼
┌─────────────────────────────────────────────────────────────────┐
│                  SHARED SERVICES LAYER                           │
├────────────────┬────────────────┬────────────────┬──────────────┤
│ Authentication │  Notifications │  File Storage  │ AI Orchestra.│
│  - JWT/OAuth2  │  - Push/SMS    │  - S3/MinIO    │  - LLM Router│
│  - MFA/2FA     │  - Email       │  - Validation  │  - Caching   │
│  - RBAC        │  - WebSocket   │  - Virus Scan  │  - Fallback  │
├────────────────┼────────────────┴────────────────┴──────────────┤
│   Analytics    │           Monitoring & Logging                  │
│  - Events      │  - Prometheus  │  - Grafana    │  - Sentry    │
│  - Metrics     │  - ELK Stack   │  - APM        │  - Alerts    │
└────────────────┴────────────────┴────────────────┴──────────────┘
                │
                ▼
┌─────────────────────────────────────────────────────────────────┐
│                     DATA LAYER                                   │
├────────────────┬────────────────┬────────────────┬──────────────┤
│  PostgreSQL    │     Redis      │    MinIO/S3    │  Message     │
│  + PostGIS     │  (Cache/Queue) │  (Object Store)│  Queue       │
│                │                │                │  (Celery)    │
└────────────────┴────────────────┴────────────────┴──────────────┘
```

## 🏗️ Component Descriptions

### Client Layer
- **Web Application**: Next.js 14+ with React, TypeScript, Tailwind CSS
- **Mobile App**: React Native for iOS and Android
- **Admin Panel**: Management interface for platform administrators

### API Gateway Layer
- **Kong/Traefik**: API Gateway for request routing and load balancing
- **Authentication**: JWT validation and OAuth2 flows
- **Rate Limiting**: Protection against abuse (100 req/min default)
- **SSL/TLS**: Certificate management with Let's Encrypt

### Microservices Layer
Each microservice is independently deployable with its own:
- FastAPI-based REST API
- SQLAlchemy ORM for database access
- Pydantic models for data validation
- Independent scaling and deployment

#### IA2GOOD (Port 8001)
- Humanitarian case management
- Volunteer matching algorithm
- Geolocation-based search
- Gamification system

#### Guardian (Port 8002)
- Security patrol management
- Incident reporting
- Real-time location tracking
- Emergency response

#### EduVerify (Port 8003)
- Document verification with AI
- Educational credential validation
- Student profile management
- Institution integration

#### MedCare (Port 8004)
- Telemedicine consultations
- AI-powered symptom analysis
- Electronic health records
- Prescription management

### Shared Services Layer

#### Authentication Service
- JWT token generation and validation
- OAuth2 Password/Client Credentials flow
- Multi-Factor Authentication (TOTP, SMS)
- Role-Based Access Control (RBAC)

#### Notification Service
- Push notifications (Firebase FCM)
- SMS messaging (Twilio)
- Email delivery (SendGrid)
- WebSocket real-time updates

#### File Storage Service
- S3-compatible object storage
- File validation (MIME type, size)
- Virus scanning (ClamAV)
- CDN integration

#### AI Orchestration
- Multi-provider LLM routing (OpenAI, Anthropic, Google)
- Response caching for cost optimization
- Automatic fallback on provider failure
- Usage tracking and cost monitoring

#### Analytics Service
- Event tracking (page views, actions, conversions)
- Metrics aggregation (Prometheus format)
- Dashboard API for real-time insights
- User journey analysis

### Data Layer

#### PostgreSQL + PostGIS
- Primary relational database
- Geospatial capabilities for location-based features
- ACID compliance for data integrity
- Connection pooling with PgBouncer

#### Redis
- Session storage
- API response caching
- Celery task queue broker
- Real-time data (WebSocket pub/sub)

#### MinIO/S3
- User uploads (photos, documents)
- System backups
- Static assets
- Versioning and encryption

#### Celery
- Asynchronous task processing
- Scheduled jobs (cron-like)
- Background workers
- Task monitoring with Flower

## 🔄 Data Flow Examples

### Example 1: User Creates a Case (IA2GOOD)

```
1. User submits case via Web App
   └─> POST /ia2good/cases

2. API Gateway validates JWT token
   └─> Forwards to IA2GOOD API (8001)

3. IA2GOOD API processes request
   ├─> Validates data with Pydantic
   ├─> Uploads photos to S3 (File Storage Service)
   ├─> Extracts geolocation (PostGIS)
   ├─> Analyzes urgency with AI (AI Orchestration)
   └─> Saves to PostgreSQL

4. Triggers notifications
   ├─> Sends push notification to nearby volunteers
   ├─> Logs event to Analytics
   └─> Creates audit log entry

5. Returns response to user
   └─> Case created successfully (201)
```

### Example 2: AI-Powered Diagnosis (MedCare)

```
1. User uploads symptom photo
   └─> POST /medcare/diagnose

2. File Storage Service processes image
   ├─> Validates MIME type (image/jpeg)
   ├─> Scans for viruses (ClamAV)
   └─> Uploads to S3

3. AI Orchestration analyzes image
   ├─> Routes to OpenAI GPT-4 Vision
   ├─> (On failure) Falls back to Google Gemini
   ├─> Caches result in Redis (TTL: 1 hour)
   └─> Returns diagnosis suggestions

4. MedCare API processes result
   ├─> Stores diagnosis in PostgreSQL
   ├─> Encrypts medical data (HIPAA compliance)
   └─> Notifies patient via email/push

5. Logs for compliance
   ├─> Audit log entry
   └─> Analytics event
```

## 🔒 Security Architecture

### Defense in Depth

```
┌─────────────────────────────────────┐
│  Layer 1: Network Security          │
│  - WAF (AWS WAF / Cloudflare)      │
│  - DDoS Protection                  │
│  - VPC Isolation                    │
└─────────────────────────────────────┘
              ▼
┌─────────────────────────────────────┐
│  Layer 2: API Gateway               │
│  - Rate Limiting                    │
│  - SSL/TLS Enforcement              │
│  - IP Whitelisting (admin)          │
└─────────────────────────────────────┘
              ▼
┌─────────────────────────────────────┐
│  Layer 3: Application Security      │
│  - JWT Authentication               │
│  - RBAC Authorization               │
│  - Input Validation (Pydantic)      │
│  - SQL Injection Prevention (ORM)   │
└─────────────────────────────────────┘
              ▼
┌─────────────────────────────────────┐
│  Layer 4: Data Security             │
│  - Encryption at Rest (AES-256)     │
│  - Encryption in Transit (TLS 1.3)  │
│  - Database Access Control          │
│  - HIPAA Compliance (MedCare)       │
└─────────────────────────────────────┘
```

## 📊 Scalability Strategy

### Horizontal Scaling
- **Microservices**: Independent scaling per service
- **Kubernetes**: Auto-scaling based on CPU/Memory
- **Database**: Read replicas for heavy read workloads
- **Caching**: Redis cluster for distributed caching

### Vertical Scaling
- **Database**: Upgrade instance types as needed
- **Redis**: Increase memory for larger cache
- **Node Groups**: Use larger EC2 instances for AI workloads

### Geographic Distribution
- **CDN**: CloudFront for static assets
- **Multi-Region**: Future expansion to US, Asia regions
- **Edge Computing**: Process data closer to users

## 🔍 Monitoring & Observability

### Metrics (Prometheus)
- Request rate, latency, error rate (RED metrics)
- Resource utilization (CPU, memory, disk)
- Custom business metrics (cases created, consultations)

### Logs (ELK Stack)
- Application logs (structured JSON)
- Access logs (API Gateway)
- Error logs (Sentry)

### Tracing (Jaeger/OpenTelemetry)
- Distributed tracing across microservices
- Performance bottleneck identification
- Request flow visualization

### Alerts
- Critical: System down, database failure
- Warning: High error rate, slow response time
- Info: Deployment completed, scaling event

## 🚀 Deployment Architecture

### Kubernetes Cluster
```
┌─────────────────────────────────────────────────┐
│                  EKS Cluster                     │
│                                                  │
│  ┌────────────┐  ┌────────────┐  ┌──────────┐ │
│  │ Namespace  │  │ Namespace  │  │ Namespace │ │
│  │ ia2good-   │  │ ia2good-   │  │ shared-   │ │
│  │ prod       │  │ staging    │  │ services  │ │
│  │            │  │            │  │           │ │
│  │ • IA2GOOD  │  │ • IA2GOOD  │  │ • Postgres│ │
│  │ • Guardian │  │ • Guardian │  │ • Redis   │ │
│  │ • EduVerify│  │ • EduVerify│  │ • MinIO   │ │
│  │ • MedCare  │  │ • MedCare  │  │ • Grafana │ │
│  │ • Frontend │  │ • Frontend │  │           │ │
│  └────────────┘  └────────────┘  └──────────┘ │
└─────────────────────────────────────────────────┘
```

### CI/CD Pipeline
```
GitHub Push ──> GitHub Actions
                     │
                     ├─> Lint & Type Check
                     ├─> Unit Tests
                     ├─> Build Docker Images
                     ├─> Security Scan
                     │
                     ├─> Deploy to Staging
                     ├─> E2E Tests
                     │
                     └─> Deploy to Production
                         (with approval)
```

## 📚 Technology Stack Summary

| Category | Technology | Purpose |
|----------|-----------|---------|
| **Frontend** | Next.js 14, React, TypeScript | Web application |
| **Backend** | FastAPI, Python 3.12 | REST APIs |
| **Database** | PostgreSQL 16 + PostGIS | Primary data store |
| **Cache** | Redis 7 | Caching, sessions, queues |
| **Storage** | MinIO / S3 | Object storage |
| **Queue** | Celery + Redis | Async tasks |
| **AI/ML** | OpenAI, Anthropic, Google AI | LLM integration |
| **Auth** | JWT, OAuth2 | Authentication |
| **Notifications** | Firebase FCM, Twilio, SendGrid | Multi-channel notifications |
| **Monitoring** | Prometheus, Grafana, Sentry | Observability |
| **Container** | Docker, Kubernetes (EKS) | Orchestration |
| **IaC** | Terraform | Infrastructure as Code |
| **CI/CD** | GitHub Actions | Automation |

## 🎯 Design Principles

1. **Microservices Architecture**: Independent services for modularity
2. **API-First Design**: Well-documented REST APIs
3. **Security by Design**: Defense in depth, encryption everywhere
4. **Cloud-Native**: Containerized, scalable, resilient
5. **Observability**: Comprehensive logging, metrics, tracing
6. **Compliance**: GDPR, HIPAA where applicable
7. **Cost Optimization**: Caching, auto-scaling, spot instances

## 📞 Support

For architecture questions: architecture@ia2good.com
