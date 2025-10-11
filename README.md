# IA2GOOD - AI for Good 🌍🤖❤️

> **Version 1.0.0** | ✅ **Production Ready** | [🇬🇧 English](README.en.md) | [🇫🇷 Français](README.fr.md) | [🇩🇪 Deutsch](README.de.md) | [🇸🇦 العربية](README.ar.md)

*Humanitarian AI platform connecting people in need with helpers - powered by artificial intelligence for maximum impact.*

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![Version](https://img.shields.io/badge/version-1.0.0-green.svg)](https://github.com/Mlaiel/ia2good/releases)
[![Docker](https://img.shields.io/badge/docker-ready-blue.svg)](https://github.com/Mlaiel/ia2good)
[![Status](https://img.shields.io/badge/status-production-success.svg)](PRODUCTION_STATUS.md)

---

## 🎯 Mission

**IA2GOOD** is an open-source humanitarian AI platform that transforms compassion into action. We leverage artificial intelligence to:

- 🔍 **Identify & Classify** humanitarian cases (homelessness assistance, animal rescue, emergencies)
- 🤝 **Match Volunteers Intelligently** based on skills, location, and availability
- 📍 **Geolocate Needs** in real-time with advanced mapping and PostGIS
- 📊 **Track Impact** with comprehensive analytics and reporting
- 🚨 **Notify Instantly** nearby volunteers who can help immediately
- 🌐 **Operate Globally** with multi-language support (100+ languages via IACherie integration)

Built on the principles of **dignity**, **respect**, and **inclusivity**, IA2GOOD bridges the gap between those seeking help and those willing to help, fostering communities where no one - human or animal - is left behind.

---

## 🌟 Platform Modules

### 1️⃣ IA2GOOD - Volunteer Management
**Port: 8001** | [API Documentation](http://localhost:8001/docs)

- 🤝 Volunteer profile creation & management
- 📍 PostGIS geospatial queries (find nearby volunteers)
- 🎯 Intelligent case-volunteer matching
- 📊 Skills & languages filtering
- ⭐ Reliability rating system
- 📈 Real-time analytics dashboard

### 2️⃣ EduVerify - Educational Verification
**Port: 8002** | [API Documentation](http://localhost:8002/docs)

- 📚 Educational content upload to S3/MinIO
- ✅ **Real Fact-Checking** (DuckDuckGo + Wikipedia APIs)
- 🧠 AI-powered quiz generation (OpenAI GPT-4o-mini)
- 📊 Analytics with real PostgreSQL data
- 🌐 Multi-language support (100+ languages)
- 💬 Real-time chatroom system (WebSocket)

### 3️⃣ MedCare-AI - Medical Assistance
**Port: 8003** | [API Documentation](http://localhost:8003/docs)

- 🏥 AI symptom checker
- 🩺 Diagnosis assistance
- 📋 Consultation management
- 📄 Medical document upload & analysis
- 💊 Prescription management
- 🎥 WebRTC telemedicine (video consultations)

---

## 🚀 Quick Start (5 Minutes)

### Prerequisites
- **Docker** 20.10+ & **Docker Compose** 2.0+
- **8GB RAM** minimum
- **20GB** disk space

### Installation

```bash
# 1. Clone repository
git clone https://github.com/Mlaiel/ia2good.git
cd ia2good

# 2. Create environment file
cat > .env << 'EOF'
DATABASE_URL=postgresql://ia2good:ia2good_password@postgres:5432/ia2good
REDIS_URL=redis://redis:6379/0
S3_ENDPOINT_URL=http://minio:9000
S3_ACCESS_KEY=minioadmin
S3_SECRET_KEY=minioadmin123
SECRET_KEY=change-this-in-production
EOF

# 3. Start all services
docker-compose up -d

# 4. Create S3 buckets
docker exec ia2good-minio mc alias set myminio http://localhost:9000 minioadmin minioadmin123
docker exec ia2good-minio mc mb myminio/eduverify-content
docker exec ia2good-minio mc mb myminio/ia2good-media

# 5. Health check
curl http://localhost:8001/health  # IA2GOOD
curl http://localhost:8002/health  # EduVerify
curl http://localhost:8003/health  # MedCare
```

### Access Services

| Service | URL | Description |
|---------|-----|-------------|
| **IA2GOOD API** | http://localhost:8001/docs | Volunteer management |
| **EduVerify API** | http://localhost:8002/docs | Educational verification |
| **MedCare API** | http://localhost:8003/docs | Medical assistance |
| **MinIO Console** | http://localhost:9001 | S3 storage (minioadmin/minioadmin123) |
| **Frontend** | http://localhost:5173 | Web interface |

---

## 🏗️ Architecture

### Infrastructure (6 Services)

```
┌─────────────────────────────────────────────────────┐
│              IA2GOOD Platform                       │
├─────────────────────────────────────────────────────┤
│                                                     │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────┐ │
│  │  PostgreSQL  │  │    Redis     │  │  MinIO   │ │
│  │   + PostGIS  │  │   Cache      │  │  (S3)    │ │
│  │   Port 5432  │  │  Port 6379   │  │ Port 9000│ │
│  └──────────────┘  └──────────────┘  └──────────┘ │
│                                                     │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────┐ │
│  │  IA2GOOD API │  │ EduVerify API│  │ MedCare  │ │
│  │   Port 8001  │  │  Port 8002   │  │Port 8003 │ │
│  └──────────────┘  └──────────────┘  └──────────┘ │
│                                                     │
└─────────────────────────────────────────────────────┘
```

### Tech Stack

**Backend:**
- FastAPI (Python 3.11+)
- SQLAlchemy ORM + GeoAlchemy2
- PostgreSQL 15 + PostGIS 3.3
- Redis 7 (Caching)
- MinIO (S3-compatible storage)

**Frontend:**
- React 18 + TypeScript
- Vite build system
- Tailwind CSS + shadcn/ui
- Mapbox GL JS

**AI/ML:**
- OpenAI GPT-4o-mini (Quiz generation)
- DuckDuckGo API (Fact-checking)
- Wikipedia API (Reliable sources)
- spaCy (NLP processing)

**Infrastructure:**
- Docker + Docker Compose
- Kubernetes-ready
- Prometheus + Grafana (Monitoring)

---

## 🧪 Tests & Validation

### E2E Test Results ✅

| Test Category | Status | Details |
|---------------|--------|---------|
| **Infrastructure** | ✅ 6/6 | All services healthy |
| **API Endpoints** | ✅ 100+ | Swagger documented |
| **Database** | ✅ 15+ tables | PostgreSQL + PostGIS |
| **S3 Uploads** | ✅ 3/3 | MinIO operational |
| **Fact-Checking** | ✅ 4/4 | Real Wikipedia sources |
| **Analytics** | ✅ Real data | PostgreSQL queries |

**Test Report**: [E2E_TEST_RESULTS.md](docs/reports/E2E_TEST_RESULTS.md)

### Run Tests

```bash
# Health checks
curl http://localhost:8001/health
curl http://localhost:8002/health
curl http://localhost:8003/health

# Run E2E test suite
bash scripts/tests/test_e2e_production.sh

# View test documentation
cat docs/reports/E2E_TEST_RESULTS.md
```

---

## 📚 Documentation

### Quick Access

- 📖 [**Quick Start Guide**](QUICKSTART.md) - 5-minute setup
- 🚀 [**Production Status**](PRODUCTION_STATUS.md) - System status
- ✅ [**Validation Report**](VALIDATION_FINALE.md) - Final validation
- 🧪 [**E2E Test Results**](docs/reports/E2E_TEST_RESULTS.md) - Test report
- 🏗️ [**Architecture**](docs/architecture/) - System architecture
- 📘 [**API Documentation**](http://localhost:8001/docs) - Swagger UI

### Module Documentation

- [IA2GOOD Backend](microservices/ia2good/README.md)
- [EduVerify Backend](microservices/eduverify/README.md)
- [MedCare Backend](microservices/medcare-ai/README.md)
- [MedCare User Guide](microservices/medcare-ai/USER_GUIDE.md)

---

## 🔧 Configuration

### Environment Variables

```bash
# Database
DATABASE_URL=postgresql://ia2good:ia2good_password@postgres:5432/ia2good

# Redis
REDIS_URL=redis://redis:6379/0

# S3/MinIO
S3_ENDPOINT_URL=http://minio:9000
S3_ACCESS_KEY=minioadmin
S3_SECRET_KEY=minioadmin123
S3_BUCKET_NAME=eduverify-content

# Security
SECRET_KEY=your-secret-key-change-in-production
JWT_ALGORITHM=HS256

# External APIs (Optional)
OPENAI_API_KEY=sk-...  # For advanced quiz generation
```

### Docker Commands

```bash
# Start all services
docker-compose up -d

# Stop all services
docker-compose down

# View logs
docker-compose logs -f [service-name]

# Restart service
docker-compose restart [service-name]

# Access database
docker exec -it ia2good-postgres psql -U ia2good -d ia2good
```

---

## 🎯 Key Features

### ✅ Real Implementations (Zero Mocks)

| Feature | Implementation | Status |
|---------|----------------|--------|
| **Fact-Checking** | DuckDuckGo + Wikipedia APIs | ✅ Real |
| **S3 Storage** | MinIO with boto3 | ✅ Real |
| **Database** | PostgreSQL 15 + PostGIS | ✅ Real |
| **Cache** | Redis 7-alpine | ✅ Real |
| **Analytics** | SQL queries with aggregations | ✅ Real |
| **Geolocation** | PostGIS spatial queries | ✅ Real |
| **Quiz Generation** | OpenAI GPT-4o-mini | ✅ Real |
| **WebRTC** | Signaling server (telemedicine) | ✅ Real |

### 🧠 AI-Powered Features

- **Intelligent Matching**: Skills + Location + Availability
- **Case Classification**: NLP-powered urgency detection
- **Fact-Checking**: Real-time verification with 2+ sources
- **Quiz Generation**: AI-generated educational quizzes
- **Symptom Analysis**: Medical AI assistance
- **Auto-Translation**: 100+ languages support (IACherie integration)

---

## 🤝 Contributing

We welcome contributions! See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

### Development Workflow

1. Fork the repository
2. Create feature branch: `git checkout -b feature/amazing-feature`
3. Commit changes: `git commit -m 'Add amazing feature'`
4. Push to branch: `git push origin feature/amazing-feature`
5. Open Pull Request

---

## 📊 Production Status

**Version**: 1.0.0  
**Status**: ✅ **PRODUCTION READY**  
**Last Update**: 2025-10-11

### Metrics

| Metric | Value | Status |
|--------|-------|--------|
| Active Services | 6/6 | ✅ 100% |
| Health Checks | 6/6 PASS | ✅ 100% |
| API Endpoints | 100+ | ✅ Documented |
| Database Tables | 15+ | ✅ Operational |
| S3 Uploads | 3/3 | ✅ Success |
| Fact-Checks | 4/4 | ✅ Real sources |
| Mocks | 0 | ✅ 100% real |

**Full Report**: [PRODUCTION_STATUS.md](PRODUCTION_STATUS.md)

---

## 🛡️ Security

- 🔐 JWT authentication
- 🔒 Password hashing (bcrypt)
- 🛡️ SQL injection prevention (ORM)
- 🔑 Environment variables for secrets
- 🌐 CORS configured
- ✅ Input validation (Pydantic)

See [SECURITY.md](SECURITY.md) for vulnerability reporting.

---

## 📄 License

**MIT License** - See [LICENSE](LICENSE) for details.

Open-source and free for humanitarian purposes.

---

## 🙏 Acknowledgments

Built with ❤️ by the open-source community.

Special thanks to:
- Contributors and volunteers worldwide
- AI/ML researchers advancing humanitarian tech
- Communities trusting us to help their neighbors
- Open-source projects we build upon

---

## 🌐 Multi-Language Support

This README is available in:
- 🇬🇧 **English** (this file)
- 🇫🇷 [**Français**](README.fr.md)
- 🇩🇪 [**Deutsch**](README.de.md)
- 🇸🇦 [**العربية**](README.ar.md)

---

## 📞 Support & Contact

- **Documentation**: [/docs](docs/)
- **Issues**: [GitHub Issues](https://github.com/Mlaiel/ia2good/issues)
- **Discussions**: [GitHub Discussions](https://github.com/Mlaiel/ia2good/discussions)

---

**Together, we leverage AI to create a more compassionate world. 🌍🤖❤️**

*"Technology in service of humanity"*
