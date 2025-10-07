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
├── microservices/           # Backend services
│   ├── shared/             # Shared models, middleware, utilities
│   ├── ia2good/            # IA2GOOD module
│   ├── guardian-agent/     # Guardian module
│   ├── eduverify/          # EduVerify module
│   └── medcare-ai/         # MedCare module
├── shared-services/         # Cross-cutting services
│   ├── authentication/     # OAuth2, JWT, 2FA, RBAC
│   ├── notifications/      # Email, SMS, Push
│   ├── file-storage/       # S3/MinIO handler
│   ├── ai-orchestration/   # LLM routing
│   └── analytics/          # Event tracking
├── infrastructure/          # DevOps and deployment
│   ├── docker/             # Docker configurations
│   ├── kubernetes/         # K8s manifests
│   └── terraform/          # IaC scripts
├── database/               # Database migrations
│   ├── migrations/         # Alembic migrations
│   └── seeds/              # Seed data
├── frontend/               # React application
│   └── src/                # React + TypeScript + Mapbox
├── tests/                  # Test suites
│   ├── unit/               # Unit tests
│   ├── integration/        # Integration tests
│   └── e2e/                # End-to-end tests
└── docs/                   # Documentation
    ├── architecture/       # Architecture docs
    ├── api/                # API documentation
    └── guides/             # Setup and user guides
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
- Kubernetes ready
- GitHub Actions CI/CD
- Prometheus + Grafana monitoring

## 🚀 Quick Start

### Prerequisites
- Node.js 20+
- Python 3.11+
- PostgreSQL 16+ with PostGIS
- Docker & Docker Compose (recommended)
- Redis 7+

### Automated Setup

Run the setup script to configure everything:

```bash
# Clone repository
git clone https://github.com/Mlaiel/ia2good.git
cd ia2good

# Run setup script
./scripts/setup.sh
```

### Manual Setup

```bash
# 1. Install dependencies
npm install
pip install -r requirements.txt

# 2. Configure environment
cp .env.example .env
# Edit .env with your configuration

# 3. Start infrastructure services
cd infrastructure/docker
docker-compose up -d postgres redis minio

# 4. Run database migrations
alembic upgrade head

# 5. Start backend (in one terminal)
uvicorn microservices.main:app --reload

# 6. Start frontend (in another terminal)
npm run dev
```

### Using Docker (Recommended)

Start all services with one command:

```bash
cd infrastructure/docker
docker-compose up -d
```

Access the services:
- Frontend: `http://localhost:3000`
- Backend API: `http://localhost:8000`
- API Docs: `http://localhost:8000/docs`
- MinIO Console: `http://localhost:9001`
- Grafana: `http://localhost:3001`
- Prometheus: `http://localhost:9090`

## 📖 Documentation

- [Integration Guide](./INTEGRATION_IACHERIE.md) - How to integrate with existing platforms
- [API Documentation](./docs/api.md) - Complete API reference
- [Database Schema](./docs/schema.md) - Database structure
- [AI Agents Guide](./docs/ai-agents.md) - AI configuration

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

