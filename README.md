# IA2GOOD - AI for Good 🌍🤖❤️

*Humanitarian AI platform connecting those who need help with those who can provide it - powered by artificial intelligence for maximum impact.*

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![GitHub](https://github.com/Mlaiel/ia2good)](https://github.com/Mlaiel/ia2good)

## 🎯 Mission

**IA2GOOD** is an open-source humanitarian AI platform that transforms compassion into action. We leverage artificial intelligence to:

- 🔍 **Identify & Classify** humanitarian cases (homeless assistance, animal rescue, emergency situations)
- 🤝 **Match Volunteers** intelligently with cases based on skills, location, and availability
- 📍 **Geolocate Needs** in real-time using advanced mapping and PostGIS
- 📊 **Track Impact** with comprehensive analytics and reporting
- 🚨 **Notify Instantly** nearby volunteers who can provide immediate help
- 🌐 **Operate Globally** with multi-language support and local community focus

Built on principles of **dignity**, **respect**, and **inclusivity**, IA2GOOD bridges the gap between those in need and those willing to help, fostering communities where no one - human or animal - is left behind.

## 🌟 Why IA2GOOD?

Traditional humanitarian efforts often struggle with:
- ❌ Inefficient volunteer coordination
- ❌ Lack of real-time information
- ❌ Poor case prioritization
- ❌ Limited geographical coverage
- ❌ No impact measurement

**IA2GOOD solves this with AI:**
- ✅ AI-powered case classification and urgency detection
- ✅ Intelligent volunteer matching algorithms
- ✅ Real-time geolocation and notifications
- ✅ Predictive analytics for resource allocation
- ✅ Comprehensive impact tracking and reporting

## ✨ Key Features

### 🧠 AI-Powered Case Management
- Automatic case classification (food, shelter, medical, animal rescue, etc.)
- Urgency level detection using NLP
- Duplicate case detection
- Case clustering for coordinated responses

### 🎯 Smart Volunteer Matching
- Skill-based matching (medical, language, transportation, etc.)
- Location-based prioritization (nearest volunteers first)
- Availability tracking and scheduling
- Volunteer reputation and reliability scoring

### 📍 Geolocation & Mapping
- Interactive map with case markers
- Real-time volunteer proximity tracking
- Geofencing for instant notifications
- Route optimization for multi-case assistance

### 📊 Impact Analytics
- Cases resolved statistics
- Volunteer activity tracking
- Response time metrics
- Community impact reports
- Export capabilities for funding reports

### 🔔 Real-time Notifications
- Push notifications for nearby cases
- SMS alerts for urgent situations
- Email digests for weekly summaries
- In-app notification center

### 🌍 Multi-language Support
- English, French, German, Spanish, Arabic, Chinese
- Auto-translation for case descriptions
- Culturally sensitive interfaces

## 🏗️ Architecture

IA2GOOD is designed as a **modular microservice** ready to integrate into larger platforms:

```
ia2good/
├── backend/          # FastAPI + SQLAlchemy + PostGIS
├── frontend/         # React + TypeScript + Mapbox
├── database/         # PostgreSQL migrations
├── ai-agents/        # NLP, classification, matching algorithms
├── docker/           # Container orchestration
└── docs/             # API documentation
```

### Tech Stack

**Backend:**
- FastAPI (Python 3.11+)
- SQLAlchemy ORM
- PostgreSQL + PostGIS
- Redis for caching
- Celery for async tasks

**Frontend:**
- React 18 + TypeScript
- Vite build system
- Tailwind CSS + shadcn/ui
- Mapbox GL JS
- React Query

**AI/ML:**
- spaCy for NLP
- scikit-learn for classification
- TensorFlow for image analysis
- OpenAI API integration (optional)

**Infrastructure:**
- Docker + Docker Compose
- Kubernetes (EKS/GKE/AKS)
- Terraform for IaC
- Alembic for database migrations
- GitHub Actions CI/CD
- Prometheus + Grafana monitoring
- Let's Encrypt SSL/TLS

## 🚀 Quick Start

### Prerequisites
- Node.js 18+
- Python 3.11+
- PostgreSQL 14+ with PostGIS
- Redis
- Docker & Docker Compose (recommended)

### Using Docker Compose (Recommended)

```bash
# Clone repository
git clone https://github.com/Mlaiel/ia2good.git
cd ia2good

# Create environment file
cp .env.example .env
# Edit .env with your configuration

# Start all services
docker-compose up -d

# Run database migrations
docker-compose exec postgres psql -U ia2good -d ia2good -f /docker-entrypoint-initdb.d/001_initial_ia2good_schema.sql
```

Services will be available at:
- Backend API: http://localhost:8000
- API Documentation: http://localhost:8000/api/docs
- Frontend: http://localhost:5173
- PostgreSQL: localhost:5432
- Redis: localhost:6379

### Manual Development Setup

```bash
# Clone repository
git clone https://github.com/Mlaiel/ia2good.git
cd ia2good

# Frontend setup
npm install
npm run dev

# Backend setup (in another terminal)
cd microservices/ia2good
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt

# Set up PostgreSQL with PostGIS
createdb ia2good
psql -U your_user -d ia2good -c "CREATE EXTENSION postgis;"
psql -U your_user -d ia2good -f ../../database/migrations/001_initial_ia2good_schema.sql

# Start Redis
redis-server

# Run backend
python main.py

# Run Celery worker (in another terminal)
celery -A tasks.celery_app worker --loglevel=info
```

## 📖 Documentation

### Core Documentation
- **[System Architecture](./docs/architecture/SYSTEM_OVERVIEW.md)** - Complete system architecture overview
- **[API Documentation](./docs/api/README.md)** - RESTful API reference for all modules
- **[Developer Setup Guide](./docs/guides/DEVELOPER_SETUP.md)** - Local development environment setup
- **[Deployment Guide](./docs/guides/DEPLOYMENT_GUIDE.md)** - Docker, Kubernetes, and cloud deployment

### Module Documentation
- **[Backend README](./microservices/ia2good/README.md)** - IA2GOOD module backend documentation
- **[Guardian Module](./microservices/guardian-agent/README.md)** - Security patrol management
- **[EduVerify Module](./microservices/eduverify/README.md)** - Document verification system
- **[MedCare Module](./microservices/medcare-ai/README.md)** - Telemedicine platform

### Infrastructure Documentation
- **[Infrastructure Progress](./INFRASTRUCTURE_PROGRESS.md)** - Infrastructure implementation status
- **[Terraform Guide](./infrastructure/terraform/README.md)** - Cloud infrastructure as code
- **[Database Migrations](./database/migrations/README.md)** - Database schema and migrations
- **[Kubernetes Manifests](./infrastructure/kubernetes/)** - K8s deployment configurations

### Implementation Tracking
- **[Checklist 1: Infrastructure](./CHECKLIST_1_INFRASTRUCTURE.md)** - Infrastructure implementation checklist
- **[Checklist 2: IA2GOOD Module](./CHECKLIST_2_MODULE_IA2GOOD.md)** - IA2GOOD module progress
- **[Checklist 3: Guardian & EduVerify](./CHECKLIST_3_MODULES_GUARDIAN_EDUVERIFY.md)** - Additional modules
- **[Checklist 4: MedCare](./CHECKLIST_4_MEDCARE_INTEGRATION.md)** - Healthcare module integration

### API Endpoints

Main endpoints:
- `POST /api/v1/ia2good/cases` - Create a case
- `GET /api/v1/ia2good/cases` - List cases
- `POST /api/v1/ia2good/volunteers` - Create volunteer profile
- `POST /api/v1/ia2good/matching/recommend` - Get volunteer recommendations
- `POST /api/v1/ia2good/assignments` - Assign volunteer to case
- `GET /api/v1/ia2good/analytics/dashboard` - Get dashboard statistics

Visit `/api/docs` for complete interactive documentation.

### Matching Algorithm

The intelligent matching algorithm scores volunteers (0-100) based on:
1. **Skills Matching** (40 points) - Required skills vs available
2. **Distance Proximity** (30 points) - Geographic distance  
3. **Availability** (15 points) - Current availability
4. **Reliability** (15 points) - Past performance

Auto-assignment threshold: ≥80 (or ≥75 for urgent cases)

## 🤝 Contributing

We welcome contributions! See [CONTRIBUTING.md](./CONTRIBUTING.md) for guidelines.

### Development Workflow
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 🛡️ Security

Security is paramount. See [SECURITY.md](./SECURITY.md) for:
- Vulnerability reporting process
- Security best practices
- Data privacy guidelines

## 📊 Impact

Since launch (coming soon):
- 🎯 **Cases Resolved:** TBD
- 🤝 **Active Volunteers:** TBD
- 🌍 **Cities Covered:** TBD
- ⏱️ **Avg Response Time:** TBD

## 🌐 Domains

- **Main:** [ia2good.com](https://ia2good.com)
- **Europe:** [ia2good.de](https://ia2good.de)
- **Info Hub:** [ia2good.info](https://ia2good.info)
- **Marketplace:** [ia2good.store](https://ia2good.store)

## 📱 Social Media

Follow our journey:
- **X/Twitter:** #IA2GOOD #AIforGood #HumanitarianAI
- **LinkedIn:** Coming soon
- **GitHub:** [@Mlaiel/ia2good](https://github.com/Mlaiel/ia2good)

## 📄 License

MIT License - See [LICENSE](./LICENSE) for details.

## 🙏 Acknowledgments

Built with ❤️ by the open-source community.

Special thanks to:
- Contributors and volunteers worldwide
- AI/ML researchers advancing humanitarian tech
- Communities trusting us to help their neighbors

---

**Together, we use AI to create a more compassionate world. 🌍🤖❤️**

*"Technology at the service of humanity"*

