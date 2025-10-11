````markdown
# 🌍 PLAN D'INTÉGRATION COMPLET IA2GOOD → IACHERIE

<div align="center">

![Version](https://img.shields.io/badge/Version-2.0.0-blue?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Architecture%20Complète-success?style=for-the-badge)
![Modules](https://img.shields.io/badge/Modules-4%20Humanitaires-orange?style=for-the-badge)

**🎯 Mission Humanitaire Globale - AI for Good Platform**

*Intégration de 4 modules humanitaires dans l'écosystème iacherie*

</div>

---

## 📋 TABLE DES MATIÈRES

1. [Vue d'Ensemble](#-vue-densemble)
2. [Architecture Globale](#-architecture-globale-des-4-modules)
3. [Module 1: IA2GOOD Core](#-module-1-ia2good-core-volontariat--solidarité)
4. [Module 2: Guardian-Agent](#-module-2-guardian-agent-protection--accessibilité)
5. [Module 3: EduVerify Interactive](#-module-3-eduverify-interactive-éducation-ia)
6. [Module 4: MedCare-AI](#-module-4-medcare-ai-santé-rurale)
7. [Infrastructure Partagée](#-infrastructure-partagée)
8. [Plan de Déploiement](#-plan-de-déploiement)
9. [Roadmap Détaillée](#-roadmap-détaillée)

---

## 🎯 VUE D'ENSEMBLE

### Vision Stratégique

**IA2GOOD** devient le hub humanitaire unifié de iacherie, regroupant 4 modules spécialisés :

| Module | Focus | Utilisateurs Cibles | Impact |
|--------|-------|---------------------|--------|
| **IA2GOOD Core** | Volontariat & Solidarité | Grand public, ONG | Coordination aide humanitaire |
| **Guardian-Agent** | Protection & Accessibilité | Sourds/Malentendants | Sécurité des personnes vulnérables |
| **EduVerify** | Éducation IA | Étudiants, Enseignants | Démocratisation éducation |
| **MedCare-AI** | Santé Rurale | Populations rurales, Médecins | Accès aux soins de base |

### Domaines & Branding

- **Principal**: ia2good.com (Hub central)
- **Guardian**: guardian.ia2good.com
- **Éducation**: edu.ia2good.com
- **Santé**: medcare.ia2good.com
- **Alternatifs**: ia2good.de | ia2good.info | ia2good.store

---

## 🏗️ ARCHITECTURE GLOBALE DES 4 MODULES

### Arbre Architectural Complet

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                      🌍 IACHERIE PLATFORM (Base)                             │
│                    Enterprise AI Ecosystem v4.0.0                            │
└─────────────────────┬───────────────────────────────────────────────────────┘
                      │
       ┌──────────────┴──────────────┐
       │   IA2GOOD HUB (Nouveau)     │
       │   Humanitarian AI Platform  │
       └──────────────┬──────────────┘
                      │
        ┌─────────────┼─────────────┬─────────────┬─────────────┐
        │             │             │             │             │
   ┌────▼────┐   ┌───▼────┐   ┌───▼────┐   ┌───▼────┐   ┌────▼────┐
   │ CORE    │   │GUARDIAN│   │ EDUVER │   │MEDCARE │   │ ADMIN   │
   │Volont.  │   │Protect.│   │  Educ. │   │ Health │   │ Center  │
   └────┬────┘   └───┬────┘   └───┬────┘   └───┬────┘   └────┬────┘
        │            │            │            │             │
   ┌────▼───────────────────────────────────────────────────▼────┐
   │           SHARED SERVICES LAYER (Partagé)                   │
   ├──────────────────────────────────────────────────────────────┤
   │ • Authentication (JWT/OAuth2) • Authorization (RBAC)        │
   │ • Database Layer • Caching (Redis) • Message Queue          │
   │ • AI Orchestration • Notification System • Analytics        │
   │ • File Storage • Geolocation • Translation (i18n)           │
   └──────────────────────────────────────────────────────────────┘
                      │
   ┌──────────────────▼──────────────────┐
   │   INFRASTRUCTURE LAYER              │
   ├──────────────────────────────────────┤
   │ • Docker/Kubernetes                 │
   │ • PostgreSQL + PostGIS + Redis      │
   │ • Monitoring (Prometheus/Grafana)   │
   │ • CI/CD (GitHub Actions)            │
   │ • Security (WAF, DDoS Protection)   │
   └──────────────────────────────────────┘
```

### Architecture des Microservices

```
┌────────────────────────────────────────────────────────────────────┐
│                    FRONTEND LAYER (Next.js 14)                     │
├────────────────────────────────────────────────────────────────────┤
│                                                                    │
│  /ia2good/                   ← Module Hub (Dashboard principal)   │
│  ├── /volunteer              ← Core Volontariat                   │
│  ├── /guardian               ← Guardian Protection                │
│  ├── /education              ← EduVerify Platform                 │
│  ├── /healthcare             ← MedCare Services                   │
│  └── /admin                  ← Gestion centralisée               │
│                                                                    │
└────────────────────────────────────────────────────────────────────┘
                               ↕ REST API / GraphQL
┌────────────────────────────────────────────────────────────────────┐
│                  API GATEWAY (Node.js Express)                     │
│              Rate Limiting • Authentication • Routing              │
└────────────────────────────────────────────────────────────────────┘
                               ↕
┌─────────────────────────────────────────────────────────────────────┐
│                    MICROSERVICES BACKEND                            │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  ┌────────────────┐  ┌────────────────┐  ┌────────────────┐      │
│  │ IA2GOOD-CORE   │  │ GUARDIAN-SVC   │  │ EDUVERIFY-SVC  │      │
│  │ (FastAPI)      │  │ (FastAPI)      │  │ (FastAPI)      │      │
│  │ Port: 8001     │  │ Port: 8002     │  │ Port: 8003     │      │
│  │                │  │                │  │                │      │
│  │• Cases API     │  │• SOS System    │  │• Quiz Gen      │      │
│  │• Volunteers    │  │• Hazards       │  │• Fact Check    │      │
│  │• Matching      │  │• Contacts      │  │• Analytics     │      │
│  │• Geolocation   │  │• Accessibility │  │• Languages     │      │
│  └────────────────┘  └────────────────┘  └────────────────┘      │
│                                                                     │
│  ┌────────────────┐  ┌────────────────┐  ┌────────────────┐      │
│  │ MEDCARE-SVC    │  │ SHARED-AI-SVC  │  │ NOTIFICATION   │      │
│  │ (FastAPI)      │  │ (Python)       │  │ SERVICE        │      │
│  │ Port: 8004     │  │ Port: 8005     │  │ Port: 8006     │      │
│  │                │  │                │  │                │      │
│  │• Symptoms      │  │• 53 AI Agents  │  │• Push (FCM)    │      │
│  │• Lab Results   │  │• ML Models     │  │• Email         │      │
│  │• Diagnosis     │  │• NLP/CV/Audio  │  │• SMS (Twilio)  │      │
│  │• Telemedicine  │  │• LLM Gateway   │  │• In-app        │      │
│  └────────────────┘  └────────────────┘  └────────────────┘      │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
                               ↕
┌─────────────────────────────────────────────────────────────────────┐
│                         DATA LAYER                                  │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  ┌──────────────────┐  ┌─────────────┐  ┌──────────────┐         │
│  │  PostgreSQL 14+  │  │   Redis     │  │   MinIO      │         │
│  │  + PostGIS       │  │   Cache     │  │File Storage  │         │
│  │                  │  │   Sessions  │  │ (Images/Docs)│         │
│  │ • ia2good_cases  │  │   Queues    │  │              │         │
│  │ • volunteers     │  │             │  │              │         │
│  │ • assignments    │  │             │  │              │         │
│  │ • guardian_data  │  │             │  │              │         │
│  │ • edu_quizzes    │  │             │  │              │         │
│  │ • med_records    │  │             │  │              │         │
│  └──────────────────┘  └─────────────┘  └──────────────┘         │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

### Flux de Données Inter-Modules

```
┌──────────────────────────────────────────────────────────────────┐
│                    EVENT-DRIVEN ARCHITECTURE                      │
└──────────────────────────────────────────────────────────────────┘

User Action → Module A → Event Bus (Redis Pub/Sub) → Module B,C,D

Exemples de flux:

1. VOLONTAIRE MEDECIN :
   User Profile (Core) → Volunteer Match → MedCare (diagnostic)
   
2. URGENCE ACCESSIBILITE :
   Guardian SOS → Notification Service → Nearby Volunteers (Core)
   
3. CONTENU EDUCATIF :
   EduVerify (nouveau quiz) → Analytics → User Dashboard (Core)
   
4. CASE MEDICAL :
   MedCare (nouveau cas) → AI Classifier → Volunteer Match (Core)
```

---

## 📊 ANALYSE DE L'EXISTANT (iacherie)

### ✅ Infrastructure à RÉUTILISER (100%)

#### Backend & API
- ✅ **FastAPI Backend** (Python) - `/backend/`
- ✅ **Node.js API Gateway** - Express déjà configuré
- ✅ **Authentication**: JWT + OAuth2 complet
- ✅ **Database**: PostgreSQL + Redis + Vector Storage
- ✅ **Microservices**: 680+ services existants
- ✅ **Payment**: Stripe + PayPal intégré

#### Frontend
- ✅ **Next.js 14 + React 18** - `/frontend/`
- ✅ **UI Components** - Design system existant
- ✅ **Routing** - App Router Next.js
- ✅ **State Management** - Déjà en place

#### AI & ML
- ✅ **53 AI Agents** - NLP, CV, Audio, Video
- ✅ **ML Infrastructure** - `/ml/`
- ✅ **Vector DB** - Pour embeddings
- ✅ **Analytics** - Système complet

#### Infrastructure
- ✅ **Docker + Kubernetes** - `/k8s/`, `/docker/`
- ✅ **Terraform** - IaC prêt
- ✅ **Monitoring** - Prometheus + Grafana
- ✅ **CI/CD** - GitHub Actions

---

---

## 📦 MODULE 1: IA2GOOD CORE (Volontariat & Solidarité)

### 🎯 Vue d'Ensemble

**Objectif**: Plateforme de coordination humanitaire avec matching intelligent volontaires-cas

**Domaine**: ia2good.com (hub principal)

**Technologies Core**:
- Backend: FastAPI (Python 3.11+)
- Frontend: Next.js 14 + React 18
- Database: PostgreSQL 14 + PostGIS
- AI: 53 agents existants + Custom NLP/CV
- Maps: Mapbox GL JS
- Real-time: Redis Pub/Sub + WebSockets

### 📂 Architecture du Module

```
microservices/ia2good-core/
├── api/
│   ├── __init__.py
│   ├── main.py                    # Point d'entrée FastAPI
│   ├── dependencies.py            # Dépendances (auth, db)
│   └── routes/
│       ├── cases.py               # CRUD cas humanitaires
│       ├── volunteers.py          # Gestion volontaires
│       ├── matching.py            # Algorithme matching AI
│       ├── geolocation.py         # Services géo (PostGIS)
│       ├── assignments.py         # Attribution cas-volontaire
│       └── analytics.py           # Statistiques & KPI
├── core/
│   ├── config.py                  # Configuration (settings)
│   ├── security.py                # JWT, permissions
│   └── database.py                # SQLAlchemy engine
├── models/
│   ├── case.py                    # Modèle Case
│   │   ├── id: UUID (PK)
│   │   ├── user_id: UUID (FK → users)
│   │   ├── type: Enum (homeless/animal/emergency)
│   │   ├── status: Enum (open/claimed/completed/cancelled)
│   │   ├── title: String(255)
│   │   ├── description: Text
│   │   ├── location: Geography(Point, 4326) [PostGIS]
│   │   ├── urgency_level: Integer (1-10)
│   │   ├── ai_classification: JSONB
│   │   ├── photos: JSONB [array URLs]
│   │   ├── created_at/updated_at: Timestamp
│   │
│   ├── volunteer.py               # Profil Volontaire
│   │   ├── id: UUID (PK)
│   │   ├── user_id: UUID (FK → users)
│   │   ├── skills: ARRAY[String] (medical, transport, etc.)
│   │   ├── languages: ARRAY[String] (fr, en, ar, de, es, zh)
│   │   ├── availability_status: Boolean
│   │   ├── reliability_score: Float (0-100)
│   │   ├── completed_cases: Integer
│   │   ├── average_response_time: Interval
│   │   ├── verification_status: Enum
│   │
│   ├── assignment.py              # Attribution Cas-Volontaire
│   │   ├── id: UUID (PK)
│   │   ├── case_id: UUID (FK → ia2good_cases)
│   │   ├── volunteer_id: UUID (FK → ia2good_volunteers)
│   │   ├── status: Enum (pending/accepted/completed/cancelled)
│   │   ├── assigned_at: Timestamp
│   │   ├── accepted_at: Timestamp
│   │   ├── completed_at: Timestamp
│   │   ├── completion_notes: Text
│   │   ├── rating: Integer (1-5)
│   │
│   └── activity.py                # Log d'activités
│       ├── id: UUID (PK)
│       ├── user_id: UUID (FK)
│       ├── action_type: String
│       ├── entity_type: String (case/volunteer/assignment)
│       ├── entity_id: UUID
│       ├── metadata: JSONB
│       ├── timestamp: Timestamp
│
├── services/
│   ├── ai_classifier.py           # Classification AI des cas
│   │   ├── classify_case_type()   # homeless/animal/emergency
│   │   ├── detect_urgency()       # 1-10 score
│   │   ├── extract_entities()     # NER (lieu, personnes, etc.)
│   │   └── detect_duplicates()    # Rayon 100m
│   │
│   ├── volunteer_matcher.py       # Matching volontaires
│   │   ├── calculate_match_score() # Skills + Distance + Availability
│   │   ├── recommend_volunteers()  # Top 10 suggestions
│   │   ├── optimize_team()         # Multi-volontaire
│   │   └── predict_availability()  # ML forecast
│   │
│   ├── geolocation.py             # Services géographiques
│   │   ├── geocode_address()      # Adresse → Coords
│   │   ├── reverse_geocode()      # Coords → Adresse
│   │   ├── calculate_distance()   # Haversine formula
│   │   ├── find_nearby_cases()    # PostGIS query
│   │   └── generate_heatmap()     # Zones à forte densité
│   │
│   ├── notification.py            # Notifications multi-canal
│   │   ├── send_push()            # Firebase Cloud Messaging
│   │   ├── send_email()           # SendGrid template
│   │   ├── send_sms()             # Twilio (urgences)
│   │   └── send_in_app()          # WebSocket real-time
│   │
│   └── analytics.py               # Analytics & Reporting
│       ├── calculate_kpis()       # Métriques clés
│       ├── generate_report()      # PDF/CSV export
│       ├── predict_trends()       # Time series forecasting
│       └── detect_anomalies()     # Unusual patterns
│
├── schemas/
│   ├── case.py                    # Pydantic models (validation)
│   ├── volunteer.py
│   ├── assignment.py
│   └── analytics.py
│
├── tests/
│   ├── test_api_cases.py
│   ├── test_matching.py
│   ├── test_geolocation.py
│   ├── test_ai_classifier.py
│   └── fixtures/
│       └── sample_data.py
│
├── alembic/                       # Database migrations
│   ├── versions/
│   │   ├── 001_initial_ia2good_schema.py
│   │   ├── 002_add_volunteer_profiles.py
│   │   └── 003_add_assignments.py
│   └── env.py
│
├── Dockerfile
├── requirements.txt
└── README.md
```

### 🗄️ Schéma de Base de Données

```sql
-- ====================================
-- IA2GOOD CORE DATABASE SCHEMA
-- ====================================

-- Enable PostGIS extension
CREATE EXTENSION IF NOT EXISTS postgis;
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- ====================================
-- TABLE: ia2good_cases
-- ====================================
CREATE TABLE ia2good_cases (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    
    -- Classification
    type VARCHAR(20) NOT NULL CHECK (type IN ('homeless', 'animal', 'emergency', 'other')),
    status VARCHAR(20) NOT NULL DEFAULT 'open' 
        CHECK (status IN ('open', 'claimed', 'in_progress', 'completed', 'cancelled')),
    
    -- Contenu
    title VARCHAR(255) NOT NULL,
    description TEXT NOT NULL,
    photos JSONB DEFAULT '[]',  -- Array of image URLs
    
    -- Géolocalisation (PostGIS)
    location GEOGRAPHY(POINT, 4326) NOT NULL,
    address TEXT,
    city VARCHAR(100),
    country VARCHAR(2),
    
    -- Urgence & AI
    urgency_level INTEGER NOT NULL DEFAULT 5 CHECK (urgency_level BETWEEN 1 AND 10),
    ai_classification JSONB,  -- {type: 'homeless', confidence: 0.95, entities: [...]}
    ai_urgency_score FLOAT,
    
    -- Métadonnées
    view_count INTEGER DEFAULT 0,
    share_count INTEGER DEFAULT 0,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMP NOT NULL DEFAULT NOW(),
    completed_at TIMESTAMP,
    
    -- Indexes
    INDEX idx_cases_type (type),
    INDEX idx_cases_status (status),
    INDEX idx_cases_urgency (urgency_level DESC),
    INDEX idx_cases_created (created_at DESC),
    INDEX idx_cases_location USING GIST (location)  -- Geospatial index
);

-- ====================================
-- TABLE: ia2good_volunteer_profiles
-- ====================================
CREATE TABLE ia2good_volunteer_profiles (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID NOT NULL UNIQUE REFERENCES users(id) ON DELETE CASCADE,
    
    -- Compétences
    skills VARCHAR(50)[] DEFAULT '{}',  -- ['medical', 'transport', 'translation', 'animal_care']
    languages VARCHAR(10)[] DEFAULT '{}',  -- ['fr', 'en', 'ar', 'de']
    certifications JSONB DEFAULT '[]',  -- [{type: 'first_aid', issued: '2024-01-01', expires: '2026-01-01'}]
    
    -- Disponibilité
    availability_status BOOLEAN DEFAULT true,
    availability_schedule JSONB,  -- {monday: ['09:00-17:00'], tuesday: [...]}
    max_distance_km INTEGER DEFAULT 10,  -- Rayon d'action
    
    -- Statistiques
    total_cases_completed INTEGER DEFAULT 0,
    total_hours_volunteered INTEGER DEFAULT 0,
    reliability_score FLOAT DEFAULT 100.0 CHECK (reliability_score BETWEEN 0 AND 100),
    average_response_time INTERVAL,
    average_rating FLOAT CHECK (average_rating BETWEEN 0 AND 5),
    
    -- Vérification
    verification_status VARCHAR(20) DEFAULT 'pending'
        CHECK (verification_status IN ('pending', 'verified', 'rejected')),
    verified_at TIMESTAMP,
    verified_by UUID REFERENCES users(id),
    background_check_completed BOOLEAN DEFAULT false,
    
    -- Métadonnées
    bio TEXT,
    profile_photo_url TEXT,
    emergency_contact JSONB,  -- {name: 'x', phone: 'x', relation: 'x'}
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMP NOT NULL DEFAULT NOW(),
    last_active_at TIMESTAMP,
    
    -- Indexes
    INDEX idx_volunteers_availability (availability_status),
    INDEX idx_volunteers_skills USING GIN (skills),
    INDEX idx_volunteers_score (reliability_score DESC),
    INDEX idx_volunteers_verified (verification_status)
);

-- ====================================
-- TABLE: ia2good_case_assignments
-- ====================================
CREATE TABLE ia2good_case_assignments (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    case_id UUID NOT NULL REFERENCES ia2good_cases(id) ON DELETE CASCADE,
    volunteer_id UUID NOT NULL REFERENCES ia2good_volunteer_profiles(id) ON DELETE CASCADE,
    
    -- État de l'attribution
    status VARCHAR(20) NOT NULL DEFAULT 'pending'
        CHECK (status IN ('pending', 'accepted', 'declined', 'in_progress', 'completed', 'cancelled')),
    
    -- Matching AI
    match_score FLOAT,  -- 0-100 score de l'algorithme AI
    match_reasons JSONB,  -- ['skill_match', 'proximity', 'availability', 'history']
    
    -- Timings
    assigned_at TIMESTAMP NOT NULL DEFAULT NOW(),
    notified_at TIMESTAMP,
    accepted_at TIMESTAMP,
    started_at TIMESTAMP,
    completed_at TIMESTAMP,
    response_time INTERVAL,  -- accepted_at - assigned_at
    completion_time INTERVAL,  -- completed_at - started_at
    
    -- Feedback
    completion_notes TEXT,
    volunteer_rating INTEGER CHECK (volunteer_rating BETWEEN 1 AND 5),
    volunteer_feedback TEXT,
    reporter_rating INTEGER CHECK (reporter_rating BETWEEN 1 AND 5),
    reporter_feedback TEXT,
    
    -- Métadonnées
    travel_distance_km FLOAT,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMP NOT NULL DEFAULT NOW(),
    
    -- Constraints
    UNIQUE (case_id, volunteer_id),  -- Un volontaire ne peut pas être assigné 2x au même cas
    INDEX idx_assignments_case (case_id),
    INDEX idx_assignments_volunteer (volunteer_id),
    INDEX idx_assignments_status (status),
    INDEX idx_assignments_score (match_score DESC)
);

-- ====================================
-- TABLE: ia2good_activity_log
-- ====================================
CREATE TABLE ia2good_activity_log (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID REFERENCES users(id) ON DELETE SET NULL,
    
    -- Action
    action_type VARCHAR(50) NOT NULL,  -- 'case_created', 'volunteer_matched', 'case_completed'
    entity_type VARCHAR(50) NOT NULL,  -- 'case', 'volunteer', 'assignment'
    entity_id UUID NOT NULL,
    
    -- Contexte
    metadata JSONB,
    ip_address INET,
    user_agent TEXT,
    
    -- Timestamp
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    
    -- Indexes
    INDEX idx_activity_user (user_id),
    INDEX idx_activity_type (action_type),
    INDEX idx_activity_entity (entity_type, entity_id),
    INDEX idx_activity_created (created_at DESC)
);

-- ====================================
-- FUNCTIONS & TRIGGERS
-- ====================================

-- Auto-update updated_at
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER update_cases_updated_at
    BEFORE UPDATE ON ia2good_cases
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_volunteers_updated_at
    BEFORE UPDATE ON ia2good_volunteer_profiles
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

-- ====================================
-- VIEWS
-- ====================================

-- Vue: Cas actifs avec volontaires assignés
CREATE VIEW v_active_cases_with_volunteers AS
SELECT 
    c.id AS case_id,
    c.title,
    c.type,
    c.urgency_level,
    c.location,
    c.created_at,
    json_agg(
        json_build_object(
            'volunteer_id', v.id,
            'volunteer_name', u.full_name,
            'assignment_status', a.status,
            'match_score', a.match_score
        )
    ) AS assigned_volunteers
FROM ia2good_cases c
LEFT JOIN ia2good_case_assignments a ON c.id = a.case_id
LEFT JOIN ia2good_volunteer_profiles v ON a.volunteer_id = v.id
LEFT JOIN users u ON v.user_id = u.id
WHERE c.status IN ('open', 'claimed', 'in_progress')
GROUP BY c.id;

-- Vue: Statistiques volontaires
CREATE VIEW v_volunteer_statistics AS
SELECT 
    v.id AS volunteer_id,
    v.user_id,
    u.full_name,
    v.total_cases_completed,
    v.reliability_score,
    v.average_rating,
    COUNT(a.id) AS active_assignments,
    AVG(a.volunteer_rating) AS recent_rating
FROM ia2good_volunteer_profiles v
JOIN users u ON v.user_id = u.id
LEFT JOIN ia2good_case_assignments a ON v.id = a.volunteer_id
    AND a.created_at > NOW() - INTERVAL '30 days'
GROUP BY v.id, u.full_name;
```

### 🔌 API Endpoints

```python
# ====================================
# CASES API
# ====================================

# Créer un cas
POST /api/v1/ia2good/cases
Request Body:
{
    "title": "Personne sans-abri dans le besoin",
    "description": "Homme d'environ 50 ans dormant sous un pont...",
    "type": "homeless",
    "location": {
        "lat": 48.8566,
        "lon": 2.3522
    },
    "urgency_level": 7,
    "photos": ["https://storage.ia2good.com/case-123-photo1.jpg"]
}
Response 201:
{
    "id": "uuid-case-123",
    "title": "Personne sans-abri dans le besoin",
    "status": "open",
    "ai_classification": {
        "type": "homeless",
        "confidence": 0.97,
        "urgency_score": 7.3,
        "entities": ["pont", "homme", "50 ans"]
    },
    "created_at": "2025-10-07T14:30:00Z"
}

# Lister les cas (avec filtres)
GET /api/v1/ia2good/cases?type=homeless&status=open&urgency_min=5&lat=48.8566&lon=2.3522&radius_km=10
Response 200:
{
    "total": 45,
    "page": 1,
    "per_page": 20,
    "cases": [
        {
            "id": "uuid-case-123",
            "title": "...",
            "type": "homeless",
            "urgency_level": 7,
            "distance_km": 2.3,
            "assigned_volunteers": 0,
            "created_at": "2025-10-07T14:30:00Z"
        },
        ...
    ]
}

# Détails d'un cas
GET /api/v1/ia2good/cases/{case_id}
Response 200:
{
    "id": "uuid-case-123",
    "user": {
        "id": "uuid-user-456",
        "name": "Marie D.",
        "avatar": "https://..."
    },
    "title": "Personne sans-abri dans le besoin",
    "description": "...",
    "type": "homeless",
    "status": "open",
    "urgency_level": 7,
    "location": {
        "lat": 48.8566,
        "lon": 2.3522,
        "address": "12 Rue de la Paix, 75002 Paris"
    },
    "photos": [...],
    "ai_classification": {...},
    "view_count": 234,
    "assigned_volunteers": [
        {
            "id": "uuid-vol-789",
            "name": "Jean M.",
            "status": "accepted",
            "match_score": 87.5
        }
    ],
    "created_at": "2025-10-07T14:30:00Z",
    "updated_at": "2025-10-07T15:45:00Z"
}

# Mettre à jour un cas
PUT /api/v1/ia2good/cases/{case_id}
PATCH /api/v1/ia2good/cases/{case_id}
Request Body:
{
    "status": "completed",
    "completion_notes": "Personne prise en charge par l'association X"
}
Response 200: {...}

# Supprimer un cas
DELETE /api/v1/ia2good/cases/{case_id}
Response 204: No Content

# ====================================
# VOLUNTEERS API
# ====================================

# Créer profil volontaire
POST /api/v1/ia2good/volunteers
Request Body:
{
    "skills": ["medical", "transport", "translation"],
    "languages": ["fr", "en", "ar"],
    "availability_status": true,
    "max_distance_km": 15,
    "bio": "Médecin bénévole avec 10 ans d'expérience"
}
Response 201: {...}

# Lister volontaires (avec filtres)
GET /api/v1/ia2good/volunteers?skills=medical&lat=48.8566&lon=2.3522&radius_km=10&available=true
Response 200:
{
    "total": 23,
    "volunteers": [
        {
            "id": "uuid-vol-789",
            "user": {
                "id": "uuid-user-101",
                "name": "Dr. Jean M.",
                "avatar": "https://..."
            },
            "skills": ["medical", "transport"],
            "reliability_score": 94.5,
            "total_cases_completed": 47,
            "average_rating": 4.8,
            "distance_km": 3.2,
            "availability_status": true
        },
        ...
    ]
}

# Profil volontaire
GET /api/v1/ia2good/volunteers/{volunteer_id}
Response 200: {...}

# Mettre à jour profil
PUT /api/v1/ia2good/volunteers/{volunteer_id}
Response 200: {...}

# ====================================
# MATCHING & ASSIGNMENTS API
# ====================================

# Recommander volontaires pour un cas (AI)
POST /api/v1/ia2good/matching/recommend
Request Body:
{
    "case_id": "uuid-case-123",
    "top_n": 10
}
Response 200:
{
    "case_id": "uuid-case-123",
    "recommendations": [
        {
            "volunteer_id": "uuid-vol-789",
            "volunteer_name": "Dr. Jean M.",
            "match_score": 92.3,
            "match_reasons": [
                "Compétence médicale requise (100% match)",
                "Proximité géographique (3.2 km)",
                "Disponibilité immédiate",
                "Fiabilité élevée (94.5%)"
            ],
            "distance_km": 3.2,
            "estimated_response_time": "15 minutes",
            "reliability_score": 94.5
        },
        ...
    ]
}

# Assigner volontaire à un cas
POST /api/v1/ia2good/matching/assign
Request Body:
{
    "case_id": "uuid-case-123",
    "volunteer_id": "uuid-vol-789"
}
Response 201:
{
    "assignment_id": "uuid-assign-456",
    "case_id": "uuid-case-123",
    "volunteer_id": "uuid-vol-789",
    "status": "pending",
    "match_score": 92.3,
    "assigned_at": "2025-10-07T16:00:00Z"
}

# Accepter/Refuser une attribution
PUT /api/v1/ia2good/assignments/{assignment_id}/accept
PUT /api/v1/ia2good/assignments/{assignment_id}/decline
Request Body:
{
    "reason": "Je suis trop loin actuellement"  # Optionnel pour refus
}
Response 200: {...}

# Compléter une attribution
PUT /api/v1/ia2good/assignments/{assignment_id}/complete
Request Body:
{
    "completion_notes": "Personne prise en charge avec succès",
    "rating": 5,  # Note du volontaire sur le cas
    "feedback": "Cas bien documenté, localisation précise"
}
Response 200: {...}

# ====================================
# GEOLOCATION API
# ====================================

# Cas sur la carte (dans un rayon)
GET /api/v1/ia2good/map/cases?lat=48.8566&lon=2.3522&radius_km=5&type=all&status=open
Response 200:
{
    "center": {"lat": 48.8566, "lon": 2.3522},
    "radius_km": 5,
    "total_cases": 12,
    "cases": [
        {
            "id": "uuid-case-123",
            "type": "homeless",
            "urgency_level": 7,
            "location": {"lat": 48.8590, "lon": 2.3530},
            "title": "...",
            "assigned": true,
            "created_at": "2025-10-07T14:30:00Z"
        },
        ...
    ]
}

# Volontaires disponibles à proximité
GET /api/v1/ia2good/map/volunteers?lat=48.8566&lon=2.3522&radius_km=10&skills=medical&available=true
Response 200:
{
    "total_volunteers": 8,
    "volunteers": [
        {
            "id": "uuid-vol-789",
            "name": "Dr. Jean M.",
            "location": {"lat": 48.8550, "lon": 2.3500},
            "distance_km": 0.8,
            "skills": ["medical", "transport"],
            "reliability_score": 94.5
        },
        ...
    ]
}

# Heatmap des zones à forte densité de cas
GET /api/v1/ia2good/map/heatmap?bounds=48.8,2.3,48.9,2.4&resolution=medium
Response 200:
{
    "bounds": {"south": 48.8, "west": 2.3, "north": 48.9, "east": 2.4},
    "resolution": "medium",
    "heatmap_data": [
        {
            "lat": 48.8566,
            "lon": 2.3522,
            "intensity": 8.5,  # Nombre de cas / densité
            "case_count": 12
        },
        ...
    ]
}

# Calculer distance entre 2 points
POST /api/v1/ia2good/map/distance
Request Body:
{
    "from": {"lat": 48.8566, "lon": 2.3522},
    "to": {"lat": 48.8590, "lon": 2.3530}
}
Response 200:
{
    "distance_km": 0.32,
    "distance_miles": 0.20,
    "estimated_walk_time": "4 minutes",
    "estimated_drive_time": "1 minute"
}

# ====================================
# ANALYTICS API
# ====================================

# Dashboard statistiques globales
GET /api/v1/ia2good/analytics/overview?period=last_30_days
Response 200:
{
    "period": {
        "start": "2025-09-07T00:00:00Z",
        "end": "2025-10-07T23:59:59Z",
        "days": 30
    },
    "cases": {
        "total_created": 345,
        "total_completed": 287,
        "completion_rate": 83.2,
        "average_urgency": 6.2,
        "by_type": {
            "homeless": 210,
            "animal": 98,
            "emergency": 37
        },
        "by_status": {
            "open": 23,
            "claimed": 15,
            "in_progress": 20,
            "completed": 287
        }
    },
    "volunteers": {
        "total_active": 156,
        "total_verified": 142,
        "average_reliability": 88.7,
        "total_hours_contributed": 1247
    },
    "response_times": {
        "average_assignment_time": "18 minutes",
        "average_completion_time": "2.3 hours",
        "median_response_time": "12 minutes"
    },
    "geographic": {
        "cities_covered": 8,
        "total_cases_by_city": [
            {"city": "Paris", "count": 156},
            {"city": "Lyon", "count": 89},
            ...
        ]
    },
    "trends": {
        "cases_trend": [
            {"date": "2025-09-07", "count": 12},
            {"date": "2025-09-08", "count": 15},
            ...
        ],
        "prediction_next_7_days": [
            {"date": "2025-10-08", "predicted_cases": 14},
            ...
        ]
    }
}

# Statistiques personnelles volontaire
GET /api/v1/ia2good/analytics/volunteer/{volunteer_id}
Response 200:
{
    "volunteer_id": "uuid-vol-789",
    "stats": {
        "total_cases_completed": 47,
        "total_hours_volunteered": 94,
        "reliability_score": 94.5,
        "average_rating": 4.8,
        "average_response_time": "14 minutes",
        "average_completion_time": "1.8 hours",
        "cases_by_type": {
            "homeless": 30,
            "animal": 12,
            "emergency": 5
        },
        "recent_activity": [...],
        "achievements": [
            {"id": "first_10_cases", "name": "Débutant Engagé", "earned_at": "..."},
            {"id": "fast_responder", "name": "Réponse Éclair", "earned_at": "..."}
        ]
    }
}

# Export rapport PDF/CSV
GET /api/v1/ia2good/analytics/export?format=pdf&period=last_30_days&include=cases,volunteers,stats
Response 200: (Binary file download)
```

### ✅ CHECKLIST DÉTAILLÉE - IA2GOOD CORE

#### 📋 Phase 1: Setup & Infrastructure 

**Backend Foundation**
- [ ] **1.1** Créer structure `/microservices/ia2good-core/`
  - [ ] Initialiser projet FastAPI avec structure MVC
  - [ ] Configurer `.env` avec variables (DATABASE_URL, REDIS_URL, SECRET_KEY)
  - [ ] Setup `requirements.txt` avec dépendances (FastAPI, SQLAlchemy, Pydantic, etc.)
  - [ ] Créer `Dockerfile` optimisé (multi-stage build)
  - [ ] Ajouter au `docker-compose.yml` principal

**Database Setup**
- [ ] **1.2** Créer schéma PostgreSQL + PostGIS
  - [ ] Activer extension PostGIS sur database
  - [ ] Créer fichier migration Alembic `001_initial_ia2good_schema.py`
  - [ ] Définir models SQLAlchemy (Case, Volunteer, Assignment, Activity)
  - [ ] Créer indexes géospatiaux (GIST pour location)
  - [ ] Créer vues SQL (v_active_cases_with_volunteers, v_volunteer_statistics)
  - [ ] Tester migration up/down

**API Foundation**
- [ ] **1.3** Implémenter API de base
  - [ ] Setup FastAPI app avec middleware (CORS, auth, logging)
  - [ ] Créer route `/health` (healthcheck)
  - [ ] Implémenter système d'authentification JWT
  - [ ] Configurer dépendances (get_db, get_current_user)
  - [ ] Setup OpenAPI docs automatiques (/docs, /redoc)
  - [ ] Configurer rate limiting (100 req/min par IP)

**Testing Infrastructure**
- [ ] **1.4** Setup environnement de tests
  - [ ] Créer database de test (ia2good_test)
  - [ ] Configurer pytest avec fixtures
  - [ ] Setup coverage.py pour mesurer couverture
  - [ ] Créer données de test (fixtures/sample_data.py)
  - [ ] Écrire premiers tests unitaires (test_models.py)

---

#### 📋 Phase 2: Core Features - Cases Management 

**Cases CRUD**
- [ ] **2.1** Implémenter gestion des cas
  - [ ] Route POST /cases (créer cas)
    - [ ] Validation Pydantic schema (CaseCreate)
    - [ ] Géocodage automatique si adresse fournie
    - [ ] Upload photos vers MinIO/S3
    - [ ] Insertion database avec transaction
  - [ ] Route GET /cases (liste paginée)
    - [ ] Filtres (type, status, urgency, date)
    - [ ] Tri (created_at, urgency_level, distance)
    - [ ] Pagination (page, per_page, total)
  - [ ] Route GET /cases/{id} (détails)
    - [ ] Inclure user, assigned_volunteers, activity_log
    - [ ] Incrémenter view_count
  - [ ] Route PUT/PATCH /cases/{id} (update)
    - [ ] Validation permissions (owner ou admin)
    - [ ] Auto-update updated_at via trigger
  - [ ] Route DELETE /cases/{id} (soft delete)
    - [ ] Marquer comme deleted plutôt que supprimer
  - [ ] Tests unitaires (>90% coverage)

**AI Classification**
- [ ] **2.2** Intégrer classification AI
  - [ ] Service `ai_classifier.py`
    - [ ] Fonction `classify_case_type()` 
      - [ ] Utiliser agent NLP existant (spaCy/BERT)
      - [ ] Retourner {type, confidence, entities}
    - [ ] Fonction `detect_urgency()`
      - [ ] Analyse sentiment + keywords
      - [ ] Score 1-10 avec explication
    - [ ] Fonction `detect_duplicates()`
      - [ ] Query PostGIS (ST_DWithin 100m radius)
      - [ ] Comparaison texte (TF-IDF similarity)
  - [ ] Intégrer dans POST /cases
    - [ ] Appel asynchrone (Celery task) si > 2s
    - [ ] Stocker résultat dans ai_classification JSONB
  - [ ] Tests ML (précision > 85% sur dataset test)

**Image Analysis**
- [ ] **2.3** Analyse des photos par Computer Vision
  - [ ] Fonction `analyze_case_photo()`
    - [ ] Détection d'objets (YOLO)
    - [ ] Classification scene (indoor/outdoor)
    - [ ] Détection personnes/animaux
  - [ ] Enrichir ai_classification avec résultats
  - [ ] Modération automatique (detect NSFW content)
  - [ ] Tests avec dataset d'images

**Geolocation Services**
- [ ] **2.4** Services géographiques
  - [ ] Route POST /map/geocode (adresse → coords)
  - [ ] Route POST /map/reverse-geocode (coords → adresse)
  - [ ] Route GET /map/cases (cas dans rayon)
    - [ ] Query PostGIS ST_DWithin
    - [ ] Calcul distance avec ST_Distance
    - [ ] Format GeoJSON pour cartes
  - [ ] Route GET /map/heatmap
    - [ ] Agrégation spatiale (grid clustering)
    - [ ] Format compatible Mapbox
  - [ ] Tests géospatiaux (vérifier précision)

---

#### 📋 Phase 3: Volunteer Management 

**Volunteer Profiles**
- [ ] **3.1** Gestion profils volontaires
  - [ ] Route POST /volunteers (créer profil)
    - [ ] Validation skills, languages, certifications
    - [ ] Initialisation scores (reliability=100)
  - [ ] Route GET /volunteers (liste filtrée)
    - [ ] Filtres (skills, languages, available, verified)
    - [ ] Tri (reliability_score, total_cases, distance)
  - [ ] Route GET /volunteers/{id} (profil complet)
    - [ ] Stats (completed_cases, hours, rating)
    - [ ] Historique récent
  - [ ] Route PUT /volunteers/{id} (update profil)
    - [ ] Update availability_status
    - [ ] Modification skills/languages
  - [ ] Route POST /volunteers/{id}/verify (admin)
    - [ ] Changer verification_status → verified
    - [ ] Envoyer notification email/push
  - [ ] Tests unitaires

**Availability Management**
- [ ] **3.2** Gestion disponibilité
  - [ ] Route PUT /volunteers/{id}/availability
    - [ ] Toggle availability_status
    - [ ] Update availability_schedule (JSON horaires)
  - [ ] Background task (Celery)
    - [ ] Auto-update availability selon schedule
    - [ ] Notifications rappel disponibilité
  - [ ] Fonction `predict_availability()`
    - [ ] ML model (time series)
    - [ ] Prédire dispo prochaines 24h
  - [ ] Tests prédiction (>75% accuracy)

**Reliability Scoring**
- [ ] **3.3** Système de notation fiabilité
  - [ ] Calculer reliability_score
    - [ ] Taux complétion cas (60% weight)
    - [ ] Temps de réponse moyen (20% weight)
    - [ ] Notes reçues (20% weight)
  - [ ] Update automatique après chaque cas
  - [ ] Trigger SQL pour recalcul
  - [ ] Afficher historique scores
  - [ ] Tests calcul scores

---

#### 📋 Phase 4: Smart Matching Algorithm 

**Matching Core Algorithm**
- [ ] **4.1** Implémenter algorithme de matching
  - [ ] Service `volunteer_matcher.py`
    - [ ] Fonction `calculate_match_score(case, volunteer)`
      - [ ] Skills matching (0-40 points)
        - [ ] Compétences requises vs disponibles
        - [ ] Bonus certifications
      - [ ] Distance proximity (0-30 points)
        - [ ] < 5km: 30pts, 5-10km: 20pts, >10km: 10pts
        - [ ] Utiliser PostGIS ST_Distance
      - [ ] Availability (0-15 points)
        - [ ] Immédiatement dispo: 15pts
        - [ ] Dispo dans 1h: 10pts, >1h: 5pts
      - [ ] Reliability history (0-15 points)
        - [ ] Score fiabilité normalisé
        - [ ] Bonus si >90% fiabilité
      - [ ] Total = 0-100 points
    - [ ] Fonction `recommend_volunteers(case_id, top_n=10)`
      - [ ] Query tous volontaires actifs
      - [ ] Calcul match_score pour chaque
      - [ ] Tri descendant + limite top_n
      - [ ] Format: [{volunteer, score, reasons}]
  - [ ] Tests unitaires matching (>90% coverage)

**Assignment Logic**
- [ ] **4.2** Logique d'attribution
  - [ ] Route POST /matching/recommend
    - [ ] Appeler recommend_volunteers()
    - [ ] Retourner top 10 matchs
  - [ ] Route POST /matching/assign
    - [ ] Créer record ia2good_case_assignments
    - [ ] Status: pending
    - [ ] Calculer et stocker match_score
  - [ ] Route POST /matching/auto-assign
    - [ ] Assigner automatiquement au meilleur match
    - [ ] Si score > 80 ET volunteer dispo
  - [ ] Tests matching accuracy

**Notification System**
- [ ] **4.3** Notifications volontaires
  - [ ] Intégrer service notification existant
  - [ ] Trigger push notification sur assignment
    - [ ] Titre: "Nouveau cas à proximité!"
    - [ ] Corps: Résumé + distance + urgence
    - [ ] Deep link vers case details
  - [ ] Email notification (backup si push échoue)
  - [ ] SMS pour cas très urgents (urgency > 8)
  - [ ] In-app notification center
  - [ ] Tests notifications (unit + integration)

**Multi-Volunteer Coordination**
- [ ] **4.4** Gestion équipes multi-volontaires
  - [ ] Fonction `optimize_team(case_id, required_skills)`
    - [ ] Identifier skills gaps
    - [ ] Recommander équipe complémentaire
    - [ ] Éviter conflits horaires
  - [ ] Route POST /matching/assign-team
    - [ ] Assigner plusieurs volontaires
    - [ ] Coordonner via group chat
  - [ ] Tests coordination équipe

---

#### 📋 Phase 5: Frontend Integration 

**Next.js Pages**
- [ ] **5.1** Créer pages frontend
  - [ ] `/frontend/app/ia2good/page.tsx`
    - [ ] Dashboard principal
    - [ ] Stats globales (KPI cards)
    - [ ] Liste cas récents
    - [ ] Carte interactive
  - [ ] `/frontend/app/ia2good/cases/page.tsx`
    - [ ] Liste paginée tous cas
    - [ ] Filtres (type, status, urgency)
    - [ ] Tri personnalisable
    - [ ] Search bar
  - [ ] `/frontend/app/ia2good/cases/[id]/page.tsx`
    - [ ] Détails complet cas
    - [ ] Galerie photos
    - [ ] Carte localisation
    - [ ] Volontaires assignés
    - [ ] Actions (claim, complete)
  - [ ] `/frontend/app/ia2good/cases/new/page.tsx`
    - [ ] Formulaire création cas
    - [ ] Upload photos (drag & drop)
    - [ ] Sélection localisation (map picker)
    - [ ] Preview avant soumission
  - [ ] Tests E2E (Playwright)

**Volunteer Pages**
- [ ] **5.2** Pages volontaires
  - [ ] `/frontend/app/ia2good/volunteers/page.tsx`
    - [ ] Annuaire volontaires
    - [ ] Filtres (skills, distance, verified)
    - [ ] Cartes profils avec stats
  - [ ] `/frontend/app/ia2good/volunteers/[id]/page.tsx`
    - [ ] Profil public volontaire
    - [ ] Stats détaillées
    - [ ] Historique cas
    - [ ] Badges/achievements
  - [ ] `/frontend/app/ia2good/volunteers/join/page.tsx`
    - [ ] Formulaire inscription volontaire
    - [ ] Sélection skills/languages
    - [ ] Upload certifications
    - [ ] Conditions d'utilisation
  - [ ] `/frontend/app/ia2good/dashboard/page.tsx`
    - [ ] Dashboard personnel volontaire
    - [ ] Cas en cours
    - [ ] Notifications
    - [ ] Stats personnelles

**Interactive Map**
- [ ] **5.3** Carte Mapbox GL JS
  - [ ] `/frontend/app/ia2good/map/page.tsx`
    - [ ] Intégration Mapbox GL JS
    - [ ] Affichage markers cas (couleur par urgence)
    - [ ] Affichage markers volontaires
    - [ ] Popup au clic (preview cas)
    - [ ] Filtres temps réel
    - [ ] Heatmap toggle
    - [ ] Geolocation user
    - [ ] Route navigation (Mapbox Directions)
  - [ ] Optimisation performance (clustering)
  - [ ] Tests E2E map

**UI Components**
- [ ] **5.4** Composants réutilisables
  - [ ] `CaseCard.tsx`
    - [ ] Affichage compact cas
    - [ ] Badge urgence
    - [ ] Infos clés (type, distance, date)
    - [ ] Actions rapides
  - [ ] `VolunteerCard.tsx`
    - [ ] Affichage profil volontaire
    - [ ] Rating stars
    - [ ] Skills badges
    - [ ] Bouton contact
  - [ ] `MapView.tsx`
    - [ ] Wrapper Mapbox
    - [ ] Gestion état markers
    - [ ] Events handlers
  - [ ] `CaseFilters.tsx`
    - [ ] Filtres dynamiques
    - [ ] Reset button
    - [ ] Save filter presets
  - [ ] `ImpactStats.tsx`
    - [ ] KPI cards avec icônes
    - [ ] Animations chiffres
    - [ ] Sparklines trends
  - [ ] Tests composants (Jest + React Testing Library)

---

#### 📋 Phase 6: Analytics & Reporting 

**Analytics Dashboard**
- [ ] **6.1** Implémentation analytics
  - [ ] Route GET /analytics/overview
    - [ ] Agréger données (cases, volunteers, assignments)
    - [ ] Calcul KPIs
    - [ ] Génération charts data
  - [ ] Route GET /analytics/volunteer/{id}
    - [ ] Stats personnelles détaillées
    - [ ] Comparaison avec moyennes
    - [ ] Achievements unlocked
  - [ ] Route GET /analytics/trends
    - [ ] Time series cases (daily/weekly)
    - [ ] Prédictions 7 jours (Prophet/ARIMA)
  - [ ] Caching Redis (TTL 5 minutes)
  - [ ] Tests analytics queries

**Report Generation**
- [ ] **6.2** Génération rapports
  - [ ] Service `report_generator.py`
    - [ ] Fonction `generate_pdf_report()`
      - [ ] Template HTML/CSS
      - [ ] Conversion PDF (WeasyPrint)
      - [ ] Include charts (matplotlib)
    - [ ] Fonction `generate_csv_export()`
      - [ ] Export données brutes
      - [ ] Format compatible Excel
  - [ ] Route GET /analytics/export
    - [ ] Paramètres (format, period, filters)
    - [ ] Stream download response
    - [ ] Logs génération reports
  - [ ] Tests génération (unit + E2E)

**Predictive Analytics**
- [ ] **6.3** Machine Learning prédictif
  - [ ] Service `predictive_analytics.py`
    - [ ] Model `predict_case_volume()`
      - [ ] Time series forecasting (Prophet)
      - [ ] Features: date, weather, events
      - [ ] Prédiction 7 jours
    - [ ] Model `predict_hotspots()`
      - [ ] Clustering géographique (DBSCAN)
      - [ ] Prédire zones à risque
    - [ ] Model `predict_volunteer_retention()`
      - [ ] Churn prediction (Random Forest)
      - [ ] Identifier volontaires à risque
  - [ ] MLflow tracking experiments
  - [ ] Scheduled retraining (weekly)
  - [ ] Tests ML (validation set >75% accuracy)

---

#### 📋 Phase 7: Advanced Features 

**Real-time Features**
- [ ] **7.1** Fonctionnalités temps réel
  - [ ] WebSocket server (FastAPI WebSocket)
    - [ ] Connection management
    - [ ] Room-based pub/sub
  - [ ] Live case updates
    - [ ] Broadcast nouveau cas à volontaires proches
    - [ ] Update status en temps réel
  - [ ] Live volunteer location (opt-in)
    - [ ] Update coords toutes les 30s
    - [ ] Affichage sur carte
  - [ ] In-app chat (assignments)
    - [ ] Chat 1-to-1 volunteer ↔ reporter
    - [ ] Chat groupe (équipes)
  - [ ] Tests WebSocket

**Gamification**
- [ ] **7.2** Système gamification
  - [ ] Table `ia2good_achievements`
    - [ ] Badges définitions
    - [ ] Unlock conditions
  - [ ] Unlock automatique achievements
    - [ ] "Premier Cas Complété"
    - [ ] "10 Cas en 7 Jours"
    - [ ] "Réponse Éclair (<10min)"
    - [ ] "Sauveur d'Animaux" (10 animal cases)
  - [ ] Leaderboard global/local
  - [ ] Points system
  - [ ] Tests gamification

**Offline Support**
- [ ] **7.3** Mode hors ligne (Progressive Web App)
  - [ ] Service Worker registration
  - [ ] Cache assets statiques
  - [ ] IndexedDB pour données
    - [ ] Queue actions offline
    - [ ] Sync on reconnection
  - [ ] Manifest.json (PWA)
  - [ ] Tests offline (Lighthouse)

---

#### 📋 Phase 8: Security & Compliance 

**Security Hardening**
- [ ] **8.1** Sécurité applicative
  - [ ] Input validation Pydantic (tous endpoints)
  - [ ] SQL injection prevention (parameterized queries)
  - [ ] XSS protection (sanitize HTML)
  - [ ] CSRF tokens (forms)
  - [ ] Rate limiting (Redis + Slowapi)
    - [ ] 100 req/min général
    - [ ] 10 req/min création cas
  - [ ] API key authentication (partenaires)
  - [ ] Audit logging (toutes actions sensibles)
  - [ ] Tests sécurité (OWASP Top 10)

**Privacy & GDPR**
- [ ] **8.2** Conformité RGPD
  - [ ] Consentement explicite (tracking, location)
  - [ ] Data minimization (collecter minimum)
  - [ ] Right to access (GET /users/me/data)
  - [ ] Right to rectify (PUT /users/me/data)
  - [ ] Right to delete (DELETE /users/me)
    - [ ] Soft delete + anonymization
    - [ ] Retention policy (2 ans)
  - [ ] Data portability (JSON export)
  - [ ] Privacy policy page
  - [ ] Cookie consent banner
  - [ ] Tests RGPD compliance

**Content Moderation**
- [ ] **8.3** Modération contenu
  - [ ] AI content moderation
    - [ ] Détection spam (keywords)
    - [ ] Détection haine/violence
    - [ ] Détection NSFW (images)
  - [ ] Human moderation queue
    - [ ] Admin dashboard review
    - [ ] Approve/reject actions
  - [ ] User reporting system
    - [ ] Report button (cas, users)
    - [ ] Report reasons
  - [ ] Auto-ban repeat offenders
  - [ ] Tests modération

---

#### 📋 Phase 9: Performance & Optimization 

**Performance Optimization**
- [ ] **9.1** Optimisations backend
  - [ ] Database indexing
    - [ ] Vérifier query plans (EXPLAIN)
    - [ ] Ajouter indexes manquants
    - [ ] Composite indexes (multi-colonnes)
  - [ ] Query optimization
    - [ ] Eager loading relations (avoid N+1)
    - [ ] Pagination efficace
    - [ ] Limit SELECT fields
  - [ ] Caching strategy
    - [ ] Redis cache (hot data)
    - [ ] Cache invalidation logic
    - [ ] ETag headers (HTTP cache)
  - [ ] Connection pooling (asyncpg)
  - [ ] Load testing (Locust, k6)
    - [ ] Simuler 1000+ users simultanés
    - [ ] Identifier bottlenecks
  - [ ] APM monitoring (Sentry, DataDog)

**Frontend Optimization**
- [ ] **9.2** Optimisations frontend
  - [ ] Code splitting (dynamic imports)
  - [ ] Image optimization (next/image)
    - [ ] Lazy loading
    - [ ] WebP format
    - [ ] Responsive sizes
  - [ ] Bundle analysis (Bundle Analyzer)
    - [ ] Réduire bundle size <500KB
  - [ ] Lighthouse audit (score >90)
    - [ ] Performance
    - [ ] Accessibility
    - [ ] Best Practices
    - [ ] SEO
  - [ ] React Query optimization
    - [ ] Stale time strategy
    - [ ] Prefetching data
  - [ ] Tests performance (Web Vitals)

---

#### 📋 Phase 10: Testing & QA 

**Unit Testing**
- [ ] **10.1** Tests unitaires complets
  - [ ] Backend unit tests (pytest)
    - [ ] Models tests (>95% coverage)
    - [ ] Services tests (>90% coverage)
    - [ ] Routes tests (>85% coverage)
    - [ ] Total backend coverage >90%
  - [ ] Frontend unit tests (Jest)
    - [ ] Components tests (>80% coverage)
    - [ ] Hooks tests (>90% coverage)
    - [ ] Utils tests (>95% coverage)
  - [ ] CI/CD integration (GitHub Actions)
    - [ ] Auto-run tests on PR
    - [ ] Block merge if tests fail

**Integration Testing**
- [ ] **10.2** Tests d'intégration
  - [ ] API integration tests
    - [ ] Flows complets (create case → assign → complete)
    - [ ] External services mocks
    - [ ] Database rollback après tests
  - [ ] E2E tests (Playwright)
    - [ ] User journeys critiques
      - [ ] Créer compte → devenir volontaire
      - [ ] Signaler cas → voir sur carte
      - [ ] Accepter cas → compléter → noter
    - [ ] Cross-browser (Chrome, Firefox, Safari)
  - [ ] Load testing (k6)
    - [ ] 1000 users simultanés
    - [ ] Response time <200ms (p95)
    - [ ] Zero errors under load

**Security Testing**
- [ ] **10.3** Tests sécurité
  - [ ] OWASP ZAP scan
  - [ ] Dependency scanning (Snyk)
  - [ ] Penetration testing (manual)
  - [ ] Security headers check
  - [ ] SSL/TLS configuration
  - [ ] Secrets scanning (git-secrets)

**UAT (User Acceptance Testing)**
- [ ] **10.4** Tests utilisateurs
  - [ ] Beta testing (20 volontaires)
    - [ ] Feedback form
    - [ ] Bug reports
    - [ ] Feature requests
  - [ ] Usability testing (5 sessions)
    - [ ] Task completion rate >90%
    - [ ] User satisfaction >4.5/5
  - [ ] Accessibility testing
    - [ ] Screen reader compatible
    - [ ] Keyboard navigation
    - [ ] WCAG 2.1 AA compliant

---

#### 📋 Phase 11: Documentation 
**Technical Documentation**
- [ ] **11.1** Documentation technique
  - [ ] API Documentation
    - [ ] OpenAPI/Swagger complete
    - [ ] Exemples requêtes/réponses
    - [ ] Error codes documentation
  - [ ] Architecture documentation
    - [ ] System diagrams
    - [ ] Database schema
    - [ ] Deployment architecture
  - [ ] Developer guides
    - [ ] Setup instructions
    - [ ] Contribution guidelines
    - [ ] Code style guide
  - [ ] README complet
    - [ ] Quick start
    - [ ] Features list
    - [ ] Tech stack
    - [ ] License

**User Documentation**
- [ ] **11.2** Documentation utilisateur
  - [ ] User guide (volunteer)
    - [ ] Inscription
    - [ ] Accepter cas
    - [ ] Compléter mission
    - [ ] FAQ
  - [ ] User guide (reporter)
    - [ ] Créer cas
    - [ ] Suivi cas
    - [ ] Contacter volontaire
  - [ ] Admin documentation
    - [ ] Modération
    - [ ] Analytics
    - [ ] Configuration
  - [ ] Video tutorials (3-5 min chacun)
    - [ ] Screencast + voiceover
    - [ ] Upload YouTube

---

#### 📋 Phase 12: Deployment & Launch 

**Staging Deployment**
- [ ] **12.1** Déploiement staging
  - [ ] Setup staging environment
    - [ ] Kubernetes namespace: ia2good-staging
    - [ ] Database: ia2good_staging
    - [ ] Domain: staging.ia2good.com
  - [ ] Deploy backend microservice
    - [ ] Docker build + push registry
    - [ ] K8s deployment apply
    - [ ] Verify health checks
  - [ ] Deploy frontend
    - [ ] Build Next.js production
    - [ ] K8s deployment
    - [ ] CDN configuration
  - [ ] Smoke tests
    - [ ] Health endpoint OK
    - [ ] Database connectivity
    - [ ] External services (Mapbox, etc.)

**Production Deployment**
- [ ] **12.2** Déploiement production
  - [ ] Blue-green deployment strategy
  - [ ] Deploy to production
    - [ ] Kubernetes namespace: ia2good-prod
    - [ ] Database migrations (zero-downtime)
    - [ ] Rolling update pods
  - [ ] DNS configuration
    - [ ] ia2good.com → production
    - [ ] SSL certificates (Let's Encrypt)
  - [ ] Monitoring setup
    - [ ] Prometheus metrics
    - [ ] Grafana dashboards
    - [ ] Alerting rules (PagerDuty)
  - [ ] Backup strategy
    - [ ] Database backups (daily)
    - [ ] File storage backups
    - [ ] Retention 30 days

**Post-Launch Monitoring**
- [ ] **12.3** Suivi post-lancement
  - [ ] Real-time monitoring (24/7)
    - [ ] Error rate < 0.1%
    - [ ] Response time < 200ms
    - [ ] Uptime > 99.9%
  - [ ] User analytics
    - [ ] Track adoption metrics
    - [ ] Identify drop-off points
    - [ ] A/B testing setup
  - [ ] Feedback collection
    - [ ] In-app feedback button
    - [ ] NPS survey (Net Promoter Score)
    - [ ] Support tickets system
  - [ ] Incident response plan
    - [ ] On-call rotation
    - [ ] Runbooks for common issues
    - [ ] Post-mortem template

---

## 🔧 MODULE 2: GUARDIAN-AGENT (Protection & Accessibilité)

### 1. Backend - Module IA2GOOD

**Nouveau microservice**: `/microservices/ia2good/`

```
microservices/ia2good/
├── api/
│   ├── cases.py              # Gestion des cas (homeless, animal)
│   ├── volunteers.py         # Profils volontaires
│   ├── matching.py           # Algorithme de matching AI
│   └── geolocation.py        # Services géo
├── models/
│   ├── case.py               # Modèle Case
│   ├── volunteer.py          # Modèle Volunteer
│   ├── assignment.py         # Modèle Assignment
│   └── location.py           # Modèle Location
├── services/
│   ├── case_classifier.py    # Classification AI (réutilise agents IA)
│   ├── volunteer_matcher.py  # Recommandation (réutilise ML)
│   ├── notification.py       # Alertes (réutilise système notif)
│   └── analytics.py          # Stats humanitaires
└── tests/
    ├── test_cases.py
    ├── test_matching.py
    └── test_geolocation.py
```

**Nouvelles tables database** (dans PostgreSQL existant):
```sql
-- Cases humanitaires
CREATE TABLE ia2good_cases (
    id UUID PRIMARY KEY,
    user_id UUID REFERENCES users(id),  -- Réutilise users existants
    type VARCHAR(20) CHECK (type IN ('homeless', 'animal')),
    status VARCHAR(20) DEFAULT 'open',
    title VARCHAR(255),
    description TEXT,
    location GEOGRAPHY(POINT, 4326),  -- PostGIS
    urgency_level INTEGER,
    ai_classification JSONB,
    created_at TIMESTAMP,
    updated_at TIMESTAMP
);

-- Profils volontaires (extension de users)
CREATE TABLE ia2good_volunteer_profiles (
    id UUID PRIMARY KEY,
    user_id UUID REFERENCES users(id),  -- Réutilise users existants
    skills VARCHAR(50)[],
    availability_status BOOLEAN DEFAULT true,
    languages VARCHAR(10)[],
    verification_status VARCHAR(20),
    created_at TIMESTAMP
);

-- Assignments cas-volontaires
CREATE TABLE ia2good_case_assignments (
    id UUID PRIMARY KEY,
    case_id UUID REFERENCES ia2good_cases(id),
    volunteer_id UUID REFERENCES ia2good_volunteer_profiles(id),
    status VARCHAR(20),
    assigned_at TIMESTAMP,
    completed_at TIMESTAMP
);
```

**Nouvelles routes API**:
```python
# /api/v1/ia2good/cases
POST   /api/v1/ia2good/cases              # Créer un cas
GET    /api/v1/ia2good/cases              # Liste des cas
GET    /api/v1/ia2good/cases/{id}         # Détails cas
PUT    /api/v1/ia2good/cases/{id}         # Mettre à jour
DELETE /api/v1/ia2good/cases/{id}         # Supprimer

# /api/v1/ia2good/volunteers
POST   /api/v1/ia2good/volunteers         # Devenir volontaire
GET    /api/v1/ia2good/volunteers         # Liste volontaires
GET    /api/v1/ia2good/volunteers/{id}    # Profil volontaire
PUT    /api/v1/ia2good/volunteers/{id}    # Mettre à jour profil

# /api/v1/ia2good/matching
POST   /api/v1/ia2good/matching/recommend # Recommandations AI
POST   /api/v1/ia2good/matching/assign    # Assigner volontaire

# /api/v1/ia2good/geolocation
GET    /api/v1/ia2good/map/cases          # Cas sur la carte
GET    /api/v1/ia2good/map/volunteers     # Volontaires proches
POST   /api/v1/ia2good/map/distance       # Calculer distance
```

---

### 2. Frontend - Section IA2GOOD

**Nouvelle section**: `/frontend/app/ia2good/`

```
frontend/app/ia2good/
├── page.tsx                  # Page principale (dashboard)
├── layout.tsx                # Layout ia2good
├── map/
│   └── page.tsx              # Carte interactive
├── cases/
│   ├── page.tsx              # Liste des cas
│   ├── [id]/page.tsx         # Détails d'un cas
│   └── new/page.tsx          # Créer un cas
├── volunteers/
│   ├── page.tsx              # Annuaire volontaires
│   ├── [id]/page.tsx         # Profil volontaire
│   └── join/page.tsx         # Devenir volontaire
├── dashboard/
│   └── page.tsx              # Dashboard personnel
└── components/
    ├── CaseCard.tsx          # Composant carte cas
    ├── VolunteerCard.tsx     # Composant carte volontaire
    ├── MapView.tsx           # Composant carte Mapbox
    ├── CaseFilters.tsx       # Filtres de recherche
    └── ImpactStats.tsx       # Statistiques d'impact
```

**Réutilise les composants UI existants de iacherie**:
- Buttons, Cards, Modals, Forms
- Layout et navigation
- Theme et couleurs
- Notifications

**Nouvelles pages dans le menu principal**:
```tsx
// frontend/app/layout.tsx (ajouter dans navigation)
const navigation = [
  // ... autres liens existants
  { name: 'IA2Good 🌍', href: '/ia2good' },
  { name: 'Map', href: '/ia2good/map' },
  { name: 'Help Cases', href: '/ia2good/cases' },
  { name: 'Volunteers', href: '/ia2good/volunteers' },
]
```

---

### 3. AI Agents Spécialisés IA2GOOD

**Réutilise les 53 agents existants** + ajout de configurations spécifiques :

```python
# microservices/ia2good/ai_config.py

# Classification automatique des cas
CASE_CLASSIFIER = {
    'agent': 'text-classification',  # Réutilise agent existant
    'model': 'bert-base-uncased',
    'labels': ['urgent', 'standard', 'low_priority']
}

# Analyse de sentiment pour déterminer urgence
SENTIMENT_ANALYZER = {
    'agent': 'sentiment-analysis',  # Réutilise agent existant
    'model': 'distilbert-base-uncased-finetuned-sst-2-english'
}

# Recommandation de volontaires
VOLUNTEER_MATCHER = {
    'agent': 'recommendation',  # Réutilise agent existant
    'features': ['skills', 'location', 'availability', 'languages']
}

# Détection d'objets dans photos de cas
IMAGE_ANALYZER = {
    'agent': 'object-detection',  # Réutilise agent existant
    'model': 'yolov8'
}

# Modération de contenu
CONTENT_MODERATOR = {
    'agent': 'content-moderation',  # Réutilise agent existant
    'model': 'detoxify'
}
```

---

### 4. Base de Données - Migrations

**Nouvelles migrations Alembic** (dans `/alembic/versions/`):

```python
# alembic/versions/2025_10_ia2good_module.py
"""Add IA2GOOD module tables

Revision ID: 2025_10_ia2good
Revises: previous_revision
Create Date: 2025-10-07

"""

def upgrade():
    # Créer tables ia2good_cases
    op.create_table(
        'ia2good_cases',
        sa.Column('id', postgresql.UUID(), nullable=False),
        sa.Column('user_id', postgresql.UUID(), nullable=False),
        sa.Column('type', sa.String(20), nullable=False),
        # ... autres colonnes
    )
    
    # Créer tables ia2good_volunteer_profiles
    # Créer tables ia2good_case_assignments
    # Créer indexes
    # Activer PostGIS si pas déjà fait

def downgrade():
    # Rollback
    op.drop_table('ia2good_case_assignments')
    op.drop_table('ia2good_volunteer_profiles')
    op.drop_table('ia2good_cases')
```

---

### 5. Configuration & Déploiement

**Mise à jour Docker Compose** (`docker-compose.yml`):
```yaml
services:
  # ... services existants (backend, frontend, redis, postgres)
  
  ia2good-service:
    build: ./microservices/ia2good
    environment:
      - DATABASE_URL=${DATABASE_URL}
      - REDIS_URL=${REDIS_URL}
      - MAPBOX_TOKEN=${MAPBOX_TOKEN}
    depends_on:
      - postgres
      - redis
    networks:
      - iacherie-network
```

**Variables d'environnement** (`.env`):
```bash
# IA2GOOD Module
IA2GOOD_ENABLED=true
IA2GOOD_BASE_URL=https://ia2good.com
MAPBOX_TOKEN=your_mapbox_token
GEOLOCATION_PROVIDER=mapbox
VOLUNTEER_MATCHING_ENABLED=true
```

**Kubernetes** (si déploiement K8s):
```yaml
# k8s/ia2good-deployment.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: ia2good-service
spec:
  replicas: 3
  selector:
    matchLabels:
      app: ia2good
  template:
    metadata:
      labels:
        app: ia2good
    spec:
      containers:
      - name: ia2good
        image: iacherie/ia2good:latest
        ports:
        - containerPort: 8001
        env:
        - name: DATABASE_URL
          valueFrom:
            secretKeyRef:
              name: postgres-secret
              key: url
```

---

## 📋 CHECKLIST D'INTÉGRATION

### Phase 1: Backend 
- [ ] Créer `/microservices/solidarity/`
- [ ] Définir modèles database (Case, Volunteer, Assignment)
- [ ] Créer migrations Alembic
- [ ] Implémenter API routes (/cases, /volunteers, /matching)
- [ ] Configurer PostGIS pour géolocalisation
- [ ] Intégrer avec AI agents existants
- [ ] Tests unitaires (90%+ coverage)
- [ ] Documentation API (OpenAPI/Swagger)

### Phase 2: Frontend 
- [ ] Créer `/frontend/app/solidarity/`
- [ ] Implémenter pages principales
  - [ ] Dashboard solidarity
  - [ ] Carte interactive (Mapbox)
  - [ ] Liste des cas
  - [ ] Profils volontaires
- [ ] Créer composants UI spécifiques
- [ ] Intégrer avec API backend
- [ ] Responsive design (mobile-first)
- [ ] Tests E2E (Playwright)

### Phase 3: AI & Matching 
- [ ] Configurer agents IA pour solidarity
- [ ] Implémenter classification de cas
- [ ] Créer algorithme de matching volontaires
- [ ] Analyse de sentiment pour urgence
- [ ] Détection d'objets dans photos
- [ ] Tests ML (précision > 85%)

### Phase 4: Infrastructure 
- [ ] Mettre à jour docker-compose.yml
- [ ] Créer Kubernetes manifests
- [ ] Configurer monitoring spécifique
- [ ] Setup CI/CD pour solidarity module
- [ ] Tests d'intégration complets
- [ ] Documentation déploiement

### Phase 5: Testing & QA 
- [ ] Tests end-to-end complets
- [ ] Tests de charge (1000+ utilisateurs)
- [ ] Tests de sécurité (OWASP)
- [ ] Tests d'accessibilité (WCAG)
- [ ] Performance testing
- [ ] UAT (User Acceptance Testing)

### Phase 6: Production 
- [ ] Déploiement staging
- [ ] Tests production-like
- [ ] Migration données (si nécessaire)
- [ ] Déploiement production
- [ ] Monitoring actif
- [ ] Formation équipe support

---

## 🔧 MODULE 2: GUARDIAN-AGENT (Protection & Accessibilité)

### 🎯 Vue d'Ensemble

**Objectif**: Assistant IA de protection pour personnes sourdes et malentendantes

**Domaine**: guardian.ia2good.com

**Technologies Spécifiques**:
- Web Audio API (détection son temps réel)
- Speech Recognition API (speech-to-text)
- Web Speech Synthesis API (text-to-speech)
- Vibration API (feedback haptique)
- Geolocation API (tracking urgences)

### 📂 Architecture du Module

```
microservices/guardian-agent/
├── api/
│   ├── routes/
│   │   ├── sos.py                  # Système SOS d'urgence
│   │   ├── hazards.py              # Détection dangers
│   │   ├── contacts.py             # Contacts urgence
│   │   ├── communication.py        # Speech ↔ Text
│   │   └── accessibility.py        # Préférences accessibilité
├── models/
│   ├── sos_alert.py               # Alertes SOS
│   ├── hazard_detection.py        # Détections dangers
│   ├── emergency_contact.py       # Contacts urgence
│   └── accessibility_profile.py   # Profil accessibilité
├── services/
│   ├── audio_analyzer.py          # Analyse audio temps réel
│   ├── hazard_classifier.py       # Classification dangers (AI)
│   ├── emergency_dispatcher.py    # Dispatch alertes SOS
│   └── speech_processor.py        # TTS/STT processing
└── tests/
```

### 🗄️ Schéma Database Guardian

```sql
-- Profils Accessibilité
CREATE TABLE guardian_profiles (
    id UUID PRIMARY KEY,
    user_id UUID REFERENCES users(id),
    hearing_level VARCHAR(20),  -- deaf, hard_of_hearing, cochlear_implant
    preferred_communication VARCHAR(20)[],  -- visual, haptic, text
    haptic_feedback BOOLEAN DEFAULT true,
    visual_alerts BOOLEAN DEFAULT true,
    auto_sos BOOLEAN DEFAULT true,
    sos_countdown INTEGER DEFAULT 10,  -- secondes
    emergency_contacts JSONB,  -- [{name, phone, relation, priority}]
    medical_info TEXT,
    created_at TIMESTAMP DEFAULT NOW()
);

-- Alertes SOS
CREATE TABLE guardian_sos_alerts (
    id UUID PRIMARY KEY,
    user_id UUID REFERENCES users(id),
    location GEOGRAPHY(POINT, 4326),
    trigger_type VARCHAR(20),  -- manual, fall_detection, panic_button
    status VARCHAR(20),  -- triggered, countdown, dispatched, cancelled
    countdown_seconds INTEGER,
    dispatched_at TIMESTAMP,
    cancelled_at TIMESTAMP,
    response_time INTERVAL,
    created_at TIMESTAMP DEFAULT NOW()
);

-- Détections Dangers
CREATE TABLE guardian_hazard_detections (
    id UUID PRIMARY KEY,
    user_id UUID REFERENCES users(id),
    hazard_type VARCHAR(50),  -- vehicle, siren, alarm, dog_bark, etc.
    confidence FLOAT,
    location GEOGRAPHY(POINT, 4326),
    audio_sample_url TEXT,
    user_feedback VARCHAR(20),  -- correct, false_positive
    created_at TIMESTAMP DEFAULT NOW()
);

-- Historique Communications
CREATE TABLE guardian_communication_log (
    id UUID PRIMARY KEY,
    user_id UUID REFERENCES users(id),
    type VARCHAR(20),  -- speech_to_text, text_to_speech
    input_text TEXT,
    output_text TEXT,
    language VARCHAR(10),
    duration_ms INTEGER,
    created_at TIMESTAMP DEFAULT NOW()
);
```

### 🔌 API Endpoints Guardian

```python
# SOS System
POST   /api/v1/guardian/sos/trigger        # Déclencher SOS manuel
PUT    /api/v1/guardian/sos/{id}/cancel    # Annuler SOS
GET    /api/v1/guardian/sos/status         # État SOS actuel

# Hazard Detection
POST   /api/v1/guardian/hazards/detect     # Analyser audio (danger)
GET    /api/v1/guardian/hazards/history    # Historique détections
PUT    /api/v1/guardian/hazards/{id}/feedback  # Feedback utilisateur

# Emergency Contacts
POST   /api/v1/guardian/contacts            # Ajouter contact
GET    /api/v1/guardian/contacts            # Liste contacts
PUT    /api/v1/guardian/contacts/{id}       # Modifier contact
DELETE /api/v1/guardian/contacts/{id}       # Supprimer contact

# Communication Tools
POST   /api/v1/guardian/speech-to-text      # Transcription audio
POST   /api/v1/guardian/text-to-speech      # Synthèse vocale
POST   /api/v1/guardian/translate           # Traduction

# Accessibility Settings
GET    /api/v1/guardian/profile             # Profil accessibilité
PUT    /api/v1/guardian/profile             # Mettre à jour profil
```

### ✅ CHECKLIST GUARDIAN-AGENT

#### Phase 1: Core SOS System 
- [ ] **1.1** Système SOS d'urgence
  - [ ] Trigger manuel (bouton panic)
  - [ ] Countdown configurable (5-30s)
  - [ ] Annulation countdown
  - [ ] Dispatch automatique après timeout
  - [ ] Notification contacts (SMS + Push)
  - [ ] Partage localisation GPS
  - [ ] Tests SOS flow

#### Phase 2: Hazard Detection 
- [ ] **2.1** Détection dangers audio
  - [ ] Capture audio (Web Audio API)
  - [ ] Classification ML (véhicules, sirènes, alarmes)
  - [ ] Alertes visuelles (flash screen)
  - [ ] Alertes haptiques (vibrations patterns)
  - [ ] Historique détections
  - [ ] Tests ML accuracy (>90%)

#### Phase 3: Communication Tools 
- [ ] **3.1** Outils communication
  - [ ] Speech-to-text temps réel
  - [ ] Text-to-speech multi-langues
  - [ ] Traduction automatique
  - [ ] Conversations sauvegardées
  - [ ] Tests TTS/STT

#### Phase 4: Emergency Contacts 
- [ ] **4.1** Gestion contacts urgence
  - [ ] CRUD contacts
  - [ ] Ordre priorité
  - [ ] Vérification numéros
  - [ ] Tests dispatch

#### Phase 5: Frontend Guardian 
- [ ] **5.1** Interface Guardian
  - [ ] Bouton SOS (grand, visible)
  - [ ] Indicateur détection active
  - [ ] Liste historique alertes
  - [ ] Paramètres accessibilité
  - [ ] Mode haute visibilité
  - [ ] Tests accessibilité (WCAG AA)

#### Phase 6: Testing & Deployment 
- [ ] **6.1** Tests complets
  - [ ] Tests unitaires (>90% coverage)
  - [ ] Tests E2E (scénarios SOS)
  - [ ] Tests accessibilité
  - [ ] Load testing
- [ ] **6.2** Déploiement
  - [ ] Staging deployment
  - [ ] Production deployment
  - [ ] Monitoring alertes

---

## 📚 MODULE 3: EDUVERIFY INTERACTIVE (Éducation IA)

### 🎯 Vue d'Ensemble

**Objectif**: Plateforme d'apprentissage avec quiz IA et fact-checking

**Domaine**: edu.ia2good.com

**Technologies Spécifiques**:
- LLM APIs (GPT-4, Claude, Gemini) pour génération quiz
- Hugging Face Transformers (fact-checking)
- MediaRecorder API (capture cours live)
- Web Speech API (transcription cours)

### 📂 Architecture du Module

```
microservices/eduverify/
├── api/
│   ├── routes/
│   │   ├── content.py              # Upload contenu éducatif
│   │   ├── quizzes.py              # Génération & gestion quiz
│   │   ├── fact_checking.py        # Vérification faits
│   │   ├── explanations.py         # Explications professionnelles
│   │   └── analytics.py            # Statistiques apprentissage
├── models/
│   ├── content.py                 # Contenu éducatif
│   ├── quiz.py                    # Quiz & questions
│   ├── user_progress.py           # Progression utilisateurs
│   └── fact_check.py              # Résultats fact-checking
├── services/
│   ├── content_processor.py       # Traitement multi-format
│   ├── quiz_generator.py          # Génération quiz (LLM)
│   ├── fact_checker.py            # Vérification faits (AI)
│   ├── explanation_generator.py   # Explications niveau universitaire
│   └── language_adapter.py        # Adaptation 100+ langues
└── tests/
```

### 🗄️ Schéma Database EduVerify

```sql
-- Contenus éducatifs
CREATE TABLE eduverify_content (
    id UUID PRIMARY KEY,
    user_id UUID REFERENCES users(id),
    title VARCHAR(255),
    content_text TEXT,
    content_type VARCHAR(20),  -- text, url, pdf, video, audio
    subject VARCHAR(100),
    language VARCHAR(10),
    dialect VARCHAR(50),
    processing_mode VARCHAR(20),  -- standard, live_lecture, real_time
    ai_analysis JSONB,  -- {topics, difficulty, key_concepts}
    created_at TIMESTAMP DEFAULT NOW()
);

-- Quiz générés
CREATE TABLE eduverify_quizzes (
    id UUID PRIMARY KEY,
    content_id UUID REFERENCES eduverify_content(id),
    title VARCHAR(255),
    subject VARCHAR(100),
    difficulty VARCHAR(20),  -- easy, medium, hard
    language VARCHAR(10),
    questions JSONB,  -- Array de questions
    professional_level VARCHAR(20),  -- undergraduate, graduate, doctorate
    created_at TIMESTAMP DEFAULT NOW()
);

-- Progression utilisateurs
CREATE TABLE eduverify_user_progress (
    id UUID PRIMARY KEY,
    user_id UUID REFERENCES users(id),
    quiz_id UUID REFERENCES eduverify_quizzes(id),
    score FLOAT,  -- 0-100
    time_spent_seconds INTEGER,
    answers JSONB,  -- {question_id: user_answer}
    completed_at TIMESTAMP,
    created_at TIMESTAMP DEFAULT NOW()
);

-- Fact-checking résultats
CREATE TABLE eduverify_fact_checks (
    id UUID PRIMARY KEY,
    content_id UUID REFERENCES eduverify_content(id),
    claim TEXT,
    verdict VARCHAR(20),  -- true, false, misleading, unverified
    confidence FLOAT,
    sources JSONB,  -- [{title, url, credibility}]
    explanation TEXT,
    created_at TIMESTAMP DEFAULT NOW()
);

-- Explications professionnelles
CREATE TABLE eduverify_explanations (
    id UUID PRIMARY KEY,
    topic VARCHAR(255),
    academic_level VARCHAR(20),
    field VARCHAR(100),
    explanation TEXT,
    references JSONB,
    language VARCHAR(10),
    created_at TIMESTAMP DEFAULT NOW()
);
```

### 🔌 API Endpoints EduVerify

```python
# Content Upload & Processing
POST   /api/v1/eduverify/content/upload      # Upload contenu (text/URL/file)
POST   /api/v1/eduverify/content/live-capture  # Capture cours live
GET    /api/v1/eduverify/content/{id}        # Détails contenu
GET    /api/v1/eduverify/content             # Liste contenus

# Quiz Generation & Management
POST   /api/v1/eduverify/quizzes/generate    # Générer quiz depuis contenu
GET    /api/v1/eduverify/quizzes             # Liste quiz
GET    /api/v1/eduverify/quizzes/{id}        # Détails quiz
POST   /api/v1/eduverify/quizzes/{id}/submit # Soumettre réponses
GET    /api/v1/eduverify/quizzes/{id}/results # Résultats quiz

# Fact-Checking
POST   /api/v1/eduverify/fact-check          # Vérifier faits
GET    /api/v1/eduverify/fact-check/{id}     # Résultat fact-check

# Professional Explanations
POST   /api/v1/eduverify/explanations/generate  # Générer explication
GET    /api/v1/eduverify/explanations/{id}   # Détails explication

# Analytics
GET    /api/v1/eduverify/analytics/user      # Statistiques utilisateur
GET    /api/v1/eduverify/analytics/quiz/{id} # Statistiques quiz
```

### ✅ CHECKLIST EDUVERIFY

#### Phase 1: Content Processing 
- [ ] **1.1** Upload & traitement contenu
  - [ ] Upload texte/URL/PDF/audio/video
  - [ ] Extraction texte (PDF, audio transcription)
  - [ ] Support 100+ langues
  - [ ] Détection dialectes régionaux
  - [ ] Analyse AI contenu
  - [ ] Tests processing multi-format

#### Phase 2: Quiz Generation 
- [ ] **2.1** Génération quiz IA
  - [ ] Intégration LLM (GPT-4, Claude, Gemini)
  - [ ] Génération questions (QCM, vrai/faux, ouvertes)
  - [ ] Adaptation difficulté
  - [ ] Multi-langues
  - [ ] Explications professionnelles
  - [ ] Tests qualité quiz (review humain)

#### Phase 3: Fact-Checking 
- [ ] **3.1** Vérification faits
  - [ ] Extraction claims du contenu
  - [ ] Recherche sources fiables
  - [ ] Classification verdict
  - [ ] Score confiance
  - [ ] Explications corrections
  - [ ] Tests fact-check accuracy

#### Phase 4: Live Lecture Capture 
- [ ] **4.1** Capture cours en direct
  - [ ] Enregistrement audio/vidéo
  - [ ] Transcription temps réel
  - [ ] Fact-checking live (<3s latency)
  - [ ] Alertes instantanées erreurs
  - [ ] Rapport post-session
  - [ ] Tests streaming

#### Phase 5: Frontend EduVerify 
- [ ] **5.1** Interface utilisateur
  - [ ] Dashboard apprentissage
  - [ ] Upload contenu (drag & drop)
  - [ ] Interface quiz interactive
  - [ ] Résultats fact-checking
  - [ ] Progression visualisée
  - [ ] Mode accessibilité (visuel/auditif/moteur)
  - [ ] Tests E2E

#### Phase 6: Analytics & Gamification 
- [ ] **6.1** Statistiques & engagement
  - [ ] Dashboard progression
  - [ ] Achievements/badges
  - [ ] Leaderboards
  - [ ] Recommandations personnalisées
  - [ ] Tests analytics

#### Phase 7: Testing & Deployment 
- [ ] **7.1** Tests & déploiement
  - [ ] Tests unitaires (>90% coverage)
  - [ ] Tests E2E complets
  - [ ] Tests accessibilité
  - [ ] Load testing (100+ users simultanés)
  - [ ] Staging deployment
  - [ ] Production deployment

---

## 🏥 MODULE 4: MEDCARE-AI (Santé Rurale)

### 🎯 Vue d'Ensemble

**Objectif**: Plateforme santé pour zones rurales avec diagnostic IA préliminaire

**Domaine**: medcare.ia2good.com

**Technologies Spécifiques**:
- Medical NLP (BioBERT, ClinicalBERT)
- OCR pour résultats labo (Tesseract, Google Vision)
- Telemedicine WebRTC
- FHIR standards (interopérabilité santé)

### 📂 Architecture du Module

```
microservices/medcare-ai/
├── api/
│   ├── routes/
│   │   ├── symptoms.py             # Saisie symptômes
│   │   ├── diagnosis.py            # Diagnostic préliminaire
│   │   ├── lab_results.py          # Analyse résultats labo
│   │   ├── telemedicine.py         # Consultations distance
│   │   └── prescriptions.py        # Aide prescriptions
├── models/
│   ├── symptom_report.py          # Rapports symptômes
│   ├── diagnosis.py               # Diagnostics AI
│   ├── lab_result.py              # Résultats laboratoire
│   ├── consultation.py            # Consultations télémed
│   └── prescription.py            # Prescriptions médicales
├── services/
│   ├── symptom_analyzer.py        # Analyse symptômes (NLP)
│   ├── diagnosis_engine.py        # Moteur diagnostic (AI)
│   ├── lab_ocr.py                 # OCR résultats labo
│   ├── image_analyzer.py          # Analyse images médicales
│   └── telemedicine_handler.py    # Gestion télémédecine
└── tests/
```

### 🗄️ Schéma Database MedCare

```sql
-- Rapports symptômes
CREATE TABLE medcare_symptom_reports (
    id UUID PRIMARY KEY,
    user_id UUID REFERENCES users(id),
    symptoms TEXT,  -- Description libre ou structurée
    duration VARCHAR(50),
    severity INTEGER CHECK (severity BETWEEN 1 AND 10),
    additional_info JSONB,  -- {fever: true, cough: 'dry', etc.}
    language VARCHAR(10),
    ai_analysis JSONB,  -- {symptoms_detected, urgency, red_flags}
    created_at TIMESTAMP DEFAULT NOW()
);

-- Diagnostics préliminaires
CREATE TABLE medcare_diagnoses (
    id UUID PRIMARY KEY,
    symptom_report_id UUID REFERENCES medcare_symptom_reports(id),
    diagnosis_text TEXT,
    confidence FLOAT,
    possible_conditions JSONB,  -- [{condition, probability, description}]
    recommendations TEXT[],
    urgency_level VARCHAR(20),  -- routine, urgent, emergency
    disclaimer TEXT,
    reviewed_by_doctor BOOLEAN DEFAULT false,
    doctor_notes TEXT,
    created_at TIMESTAMP DEFAULT NOW()
);

-- Résultats laboratoire
CREATE TABLE medcare_lab_results (
    id UUID PRIMARY KEY,
    user_id UUID REFERENCES users(id),
    file_url TEXT,
    file_type VARCHAR(20),  -- pdf, jpg, png
    extracted_text TEXT,  -- OCR result
    ai_interpretation JSONB,  -- {findings, abnormalities, urgency}
    reviewed_by_doctor BOOLEAN DEFAULT false,
    doctor_review TEXT,
    created_at TIMESTAMP DEFAULT NOW()
);

-- Consultations télémédecine
CREATE TABLE medcare_consultations (
    id UUID PRIMARY KEY,
    patient_id UUID REFERENCES users(id),
    doctor_id UUID REFERENCES users(id),
    related_diagnosis_id UUID REFERENCES medcare_diagnoses(id),
    status VARCHAR(20),  -- scheduled, ongoing, completed, cancelled
    scheduled_at TIMESTAMP,
    started_at TIMESTAMP,
    ended_at TIMESTAMP,
    duration_minutes INTEGER,
    consultation_notes TEXT,
    prescription_id UUID,
    created_at TIMESTAMP DEFAULT NOW()
);

-- Prescriptions médicales
CREATE TABLE medcare_prescriptions (
    id UUID PRIMARY KEY,
    consultation_id UUID REFERENCES medcare_consultations(id),
    patient_id UUID REFERENCES users(id),
    doctor_id UUID REFERENCES users(id),
    medications JSONB,  -- [{name, dosage, frequency, duration}]
    instructions TEXT,
    issued_at TIMESTAMP DEFAULT NOW(),
    expires_at TIMESTAMP
);

-- Aide prescriptions (solidarité)
CREATE TABLE medcare_prescription_requests (
    id UUID PRIMARY KEY,
    patient_id UUID REFERENCES users(id),
    prescription_id UUID,
    medicine_name VARCHAR(255),
    dosage VARCHAR(100),
    location VARCHAR(255),
    urgency VARCHAR(20),  -- low, medium, high, critical
    status VARCHAR(20),  -- open, pledged, fulfilled
    notes TEXT,
    created_at TIMESTAMP DEFAULT NOW()
);
```

### 🔌 API Endpoints MedCare

```python
# Symptom Input & Analysis
POST   /api/v1/medcare/symptoms              # Soumettre symptômes
POST   /api/v1/medcare/symptoms/voice        # Symptômes vocal (STT)
GET    /api/v1/medcare/symptoms/{id}         # Détails rapport
GET    /api/v1/medcare/symptoms              # Historique symptômes

# Preliminary Diagnosis
GET    /api/v1/medcare/diagnosis/{symptom_id}  # Diagnostic préliminaire
PUT    /api/v1/medcare/diagnosis/{id}/feedback # Feedback utilisateur

# Lab Results Analysis
POST   /api/v1/medcare/lab-results/upload    # Upload résultats labo
GET    /api/v1/medcare/lab-results/{id}      # Détails analyse
PUT    /api/v1/medcare/lab-results/{id}/review # Revue médecin

# Telemedicine
POST   /api/v1/medcare/consultations/request # Demander consultation
GET    /api/v1/medcare/consultations         # Liste consultations
PUT    /api/v1/medcare/consultations/{id}/start # Démarrer consult
PUT    /api/v1/medcare/consultations/{id}/end # Terminer consult
POST   /api/v1/medcare/consultations/{id}/notes # Ajouter notes

# Prescriptions
POST   /api/v1/medcare/prescriptions         # Créer prescription
GET    /api/v1/medcare/prescriptions/{id}    # Détails prescription
GET    /api/v1/medcare/prescriptions         # Liste prescriptions

# Prescription Aid (Solidarity)
POST   /api/v1/medcare/prescription-aid/request  # Demander aide
GET    /api/v1/medcare/prescription-aid          # Liste demandes
PUT    /api/v1/medcare/prescription-aid/{id}/pledge # Promettre aide
PUT    /api/v1/medcare/prescription-aid/{id}/fulfill # Confirmer aide
```

### ✅ CHECKLIST MEDCARE-AI

#### Phase 1: Symptom Analysis 
- [ ] **1.1** Saisie & analyse symptômes
  - [ ] Formulaire symptômes (texte libre + structuré)
  - [ ] Input vocal (speech-to-text)
  - [ ] Support multi-langues (dialectes ruraux)
  - [ ] NLP medical (extraction entités)
  - [ ] Classification urgence
  - [ ] Tests NLP medical

#### Phase 2: Diagnosis Engine 
- [ ] **2.1** Moteur diagnostic AI
  - [ ] Modèle ML diagnostic (BioBERT/ClinicalBERT)
  - [ ] Base connaissances médicales
  - [ ] Génération diagnostics préliminaires
  - [ ] Score confiance
  - [ ] Recommandations
  - [ ] Disclaimer médical clair
  - [ ] Tests diagnostic accuracy (validation médicale)

#### Phase 3: Lab Results Analysis 
- [ ] **3.1** Analyse résultats labo
  - [ ] Upload PDF/images résultats
  - [ ] OCR extraction texte
  - [ ] Parsing valeurs (numériques, unités)
  - [ ] Comparaison valeurs normales
  - [ ] Détection anomalies
  - [ ] Explication résultats (langage simple)
  - [ ] Tests OCR accuracy

#### Phase 4: Telemedicine Platform 
- [ ] **4.1** Télémédecine
  - [ ] WebRTC video/audio calls
  - [ ] Scheduling consultations
  - [ ] Waiting room virtuelle
  - [ ] Chat text pendant appel
  - [ ] Partage écran (résultats labo)
  - [ ] Enregistrement consultation (avec consentement)
  - [ ] Tests WebRTC multi-browser

#### Phase 5: Prescription System 
- [ ] **5.1** Gestion prescriptions
  - [ ] Création prescriptions électroniques
  - [ ] Validation médecin
  - [ ] Format standard (FHIR)
  - [ ] Aide prescription (solidarité)
  - [ ] Matching patient-donateur
  - [ ] Tests prescription flow

#### Phase 6: Frontend MedCare 
- [ ] **6.1** Interface MedCare
  - [ ] Dashboard patient
  - [ ] Formulaire symptômes intuitif
  - [ ] Affichage diagnostic (clair, rassurant)
  - [ ] Upload résultats labo (drag & drop)
  - [ ] Interface téléconsultation
  - [ ] Historique médical
  - [ ] Mode accessibilité (rural, faible literacy)
  - [ ] Tests E2E

#### Phase 7: Doctor Portal 
- [ ] **7.1** Portail médecins bénévoles
  - [ ] Dashboard médecin
  - [ ] Queue cas à reviewer
  - [ ] Outils validation diagnostic AI
  - [ ] Interface téléconsultation
  - [ ] Création prescriptions
  - [ ] Statistiques contributions
  - [ ] Tests portail médecin

#### Phase 8: Compliance & Security 
- [ ] **8.1** Conformité médicale
  - [ ] Disclaimer médical obligatoire
  - [ ] Consentement éclairé
  - [ ] HIPAA compliance (US)
  - [ ] GDPR (EU)
  - [ ] Encryption données santé (AES-256)
  - [ ] Audit logs toutes actions
  - [ ] Tests sécurité (penetration test)

#### Phase 9: Testing & Validation
- [ ] **9.1** Tests médicaux
  - [ ] Validation diagnostic par médecins (>20 cas)
  - [ ] Tests précision OCR (>95%)
  - [ ] Tests NLP medical (>90% accuracy)
  - [ ] Tests end-to-end flows complets
  - [ ] Load testing
- [ ] **9.2** Beta testing
  - [ ] Pilote avec clinique rurale (50 patients)
  - [ ] Feedback médecins & patients
  - [ ] Ajustements UX

#### Phase 10: Deployment 
- [ ] **10.1** Déploiement production
  - [ ] Staging deployment
  - [ ] Medical data backup (quotidien)
  - [ ] Production deployment
  - [ ] Monitoring santé système
  - [ ] Support 24/7 (urgences médicales)

---

## 🔗 INFRASTRUCTURE PARTAGÉE

### 🎯 Services Communs aux 4 Modules

```
shared-services/
├── authentication/
│   ├── oauth2_server.py          # OAuth2 + JWT
│   ├── mfa_handler.py            # 2FA (TOTP, SMS)
│   └── rbac.py                   # Role-Based Access Control
├── notifications/
│   ├── push_service.py           # Firebase Cloud Messaging
│   ├── sms_service.py            # Twilio/Africa's Talking
│   ├── email_service.py          # SendGrid/AWS SES
│   └── in_app_notifications.py   # WebSocket notifications
├── file_storage/
│   ├── s3_handler.py             # MinIO/AWS S3
│   └── file_validator.py         # Virus scan, format check
├── ai_orchestration/
│   ├── llm_router.py             # Route vers GPT-4/Claude/Gemini
│   ├── model_cache.py            # Cache réponses fréquentes
│   └── fallback_handler.py       # Fallback si API down
├── analytics/
│   ├── event_collector.py        # Collecte événements
│   ├── metrics_aggregator.py     # Agrégation métriques
│   └── dashboard_api.py          # API analytics
└── monitoring/
    ├── health_checks.py          # Healthchecks services
    ├── error_tracker.py          # Sentry integration
    └── performance_monitor.py    # APM (Application Performance)
```

### 🔐 Services Infrastructure

```sql
-- Utilisateurs unifiés (partagé tous modules)
CREATE TABLE users (
    id UUID PRIMARY KEY,
    email VARCHAR(255) UNIQUE,
    phone VARCHAR(20),
    password_hash VARCHAR(255),
    full_name VARCHAR(255),
    avatar_url TEXT,
    language VARCHAR(10) DEFAULT 'fr',
    timezone VARCHAR(50),
    status VARCHAR(20),  -- active, suspended, deleted
    last_login_at TIMESTAMP,
    created_at TIMESTAMP DEFAULT NOW()
);

-- Rôles & permissions
CREATE TABLE user_roles (
    id UUID PRIMARY KEY,
    user_id UUID REFERENCES users(id),
    module VARCHAR(50),  -- ia2good, guardian, eduverify, medcare
    role VARCHAR(50),  -- admin, volunteer, patient, doctor, student
    granted_at TIMESTAMP DEFAULT NOW()
);

-- Notifications unifiées
CREATE TABLE notifications (
    id UUID PRIMARY KEY,
    user_id UUID REFERENCES users(id),
    type VARCHAR(50),  -- push, sms, email, in_app
    channel VARCHAR(50),  -- ia2good, guardian, eduverify, medcare
    title VARCHAR(255),
    message TEXT,
    data JSONB,  -- Payload spécifique
    read BOOLEAN DEFAULT false,
    sent_at TIMESTAMP,
    created_at TIMESTAMP DEFAULT NOW()
);

-- Fichiers partagés
CREATE TABLE files (
    id UUID PRIMARY KEY,
    user_id UUID REFERENCES users(id),
    module VARCHAR(50),
    filename VARCHAR(255),
    file_type VARCHAR(50),
    file_size INTEGER,
    storage_path TEXT,
    virus_scanned BOOLEAN DEFAULT false,
    created_at TIMESTAMP DEFAULT NOW()
);
```

### ✅ CHECKLIST INFRASTRUCTURE PARTAGÉE

#### Phase 1: Authentication Centralisée 
- [ ] **1.1** OAuth2 + JWT
  - [ ] Token generation (access + refresh)
  - [ ] Token validation middleware
  - [ ] Role-Based Access Control (RBAC)
  - [ ] Multi-Factor Authentication (2FA)
  - [ ] Social login (Google, Facebook)
  - [ ] Tests auth flows

#### Phase 2: Notifications Multi-Canal 
- [ ] **2.1** Service notifications
  - [ ] Push notifications (Firebase)
  - [ ] SMS (Twilio/Africa's Talking)
  - [ ] Email (SendGrid/AWS SES)
  - [ ] In-app (WebSocket)
  - [ ] Notification preferences par user
  - [ ] Rate limiting
  - [ ] Tests delivery

#### Phase 3: File Storage 
- [ ] **3.1** Stockage fichiers
  - [ ] MinIO/S3 setup
  - [ ] Upload API (multipart)
  - [ ] Virus scanning (ClamAV)
  - [ ] Format validation
  - [ ] CDN integration
  - [ ] Tests upload/download

#### Phase 4: AI Orchestration 
- [ ] **4.1** Gestion AI centralisée
  - [ ] LLM router (GPT-4, Claude, Gemini)
  - [ ] API key rotation
  - [ ] Response caching (Redis)
  - [ ] Fallback logic
  - [ ] Cost tracking
  - [ ] Tests AI failover

#### Phase 5: Analytics & Monitoring 
- [ ] **5.1** Observabilité
  - [ ] Prometheus metrics
  - [ ] Grafana dashboards
  - [ ] Sentry error tracking
  - [ ] ELK Stack (logs)
  - [ ] APM (Application Performance Monitoring)
  - [ ] Tests monitoring alerts

---

## 🐳 ARCHITECTURE DÉPLOIEMENT

### Kubernetes Cluster Setup

```yaml
# Architecture Kubernetes
kubernetes/
├── namespaces/
│   ├── ia2good.yaml
│   ├── guardian.yaml
│   ├── eduverify.yaml
│   ├── medcare.yaml
│   └── shared-services.yaml
├── services/
│   ├── api-gateway.yaml         # Kong/Traefik
│   ├── postgres.yaml            # PostgreSQL cluster
│   ├── redis.yaml               # Redis cluster
│   ├── minio.yaml               # Object storage
│   └── monitoring.yaml          # Prometheus + Grafana
├── deployments/
│   ├── ia2good-api.yaml
│   ├── guardian-api.yaml
│   ├── eduverify-api.yaml
│   ├── medcare-api.yaml
│   └── frontend.yaml            # Next.js frontend
├── ingress/
│   └── ingress-rules.yaml       # Routing rules
└── volumes/
    ├── postgres-pvc.yaml
    └── minio-pvc.yaml
```

### Services Docker

```yaml
# docker-compose.yml (dev environment)
version: '3.8'

services:
  # API Gateway
  kong:
    image: kong:3.4
    ports:
      - "8000:8000"  # Proxy
      - "8001:8001"  # Admin API
    environment:
      KONG_DATABASE: postgres
      KONG_PG_HOST: postgres
      KONG_PG_DATABASE: kong
      KONG_PG_USER: kong
      KONG_PG_PASSWORD: ${KONG_PASSWORD}
    depends_on:
      - postgres

  # PostgreSQL + PostGIS
  postgres:
    image: postgis/postgis:16-3.4
    ports:
      - "5432:5432"
    environment:
      POSTGRES_DB: ia2good
      POSTGRES_USER: ia2good
      POSTGRES_PASSWORD: ${DB_PASSWORD}
    volumes:
      - postgres_data:/var/lib/postgresql/data

  # Redis (cache + queues)
  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"
    volumes:
      - redis_data:/data

  # MinIO (S3-compatible)
  minio:
    image: minio/minio:latest
    ports:
      - "9000:9000"
      - "9001:9001"
    environment:
      MINIO_ROOT_USER: ${MINIO_USER}
      MINIO_ROOT_PASSWORD: ${MINIO_PASSWORD}
    volumes:
      - minio_data:/data
    command: server /data --console-address ":9001"

  # Celery Workers (async tasks)
  celery-worker:
    build: ./microservices
    command: celery -A tasks worker --loglevel=info
    environment:
      REDIS_URL: redis://redis:6379
      DATABASE_URL: postgresql://ia2good:${DB_PASSWORD}@postgres:5432/ia2good
    depends_on:
      - redis
      - postgres

  # Monitoring: Prometheus
  prometheus:
    image: prom/prometheus:latest
    ports:
      - "9090:9090"
    volumes:
      - ./monitoring/prometheus.yml:/etc/prometheus/prometheus.yml
      - prometheus_data:/prometheus

  # Monitoring: Grafana
  grafana:
    image: grafana/grafana:latest
    ports:
      - "3001:3000"
    environment:
      GF_SECURITY_ADMIN_PASSWORD: ${GRAFANA_PASSWORD}
    volumes:
      - grafana_data:/var/lib/grafana

volumes:
  postgres_data:
  redis_data:
  minio_data:
  prometheus_data:
  grafana_data:
```

### ✅ CHECKLIST DÉPLOIEMENT

#### Phase 1: Infrastructure Setup 
- [ ] **1.1** Kubernetes cluster
  - [ ] Provision cluster (GKE/EKS/AKS)
  - [ ] Configure namespaces
  - [ ] Setup network policies
  - [ ] Install cert-manager (SSL)
  - [ ] Configure DNS
  - [ ] Tests cluster health

#### Phase 2: Base Services 
- [ ] **2.1** Services fondamentaux
  - [ ] Deploy PostgreSQL cluster (replicas)
  - [ ] Deploy Redis cluster
  - [ ] Deploy MinIO/S3
  - [ ] Deploy RabbitMQ/Kafka
  - [ ] Setup backups automatiques
  - [ ] Tests failover

#### Phase 3: API Gateway 
- [ ] **3.1** Gateway & routing
  - [ ] Deploy Kong/Traefik
  - [ ] Configure routing rules
  - [ ] Rate limiting
  - [ ] CORS policies
  - [ ] SSL termination
  - [ ] Tests routing

#### Phase 4: Microservices Deployment 
- [ ] **4.1** Deploy Module 1 (IA2GOOD)
  - [ ] Build Docker images
  - [ ] Deploy API pods
  - [ ] Configure autoscaling (HPA)
  - [ ] Health checks
  - [ ] Tests E2E
  
- [ ] **4.2** Deploy Module 2 (Guardian)
  - [ ] Deploy Guardian API
  - [ ] Configure WebSocket server
  - [ ] Tests Guardian flows
  
- [ ] **4.3** Deploy Module 3 (EduVerify)
  - [ ] Deploy EduVerify API
  - [ ] Configure LLM integrations
  - [ ] Tests quiz generation
  
- [ ] **4.4** Deploy Module 4 (MedCare)
  - [ ] Deploy MedCare API
  - [ ] Configure WebRTC server
  - [ ] Tests telemedicine

#### Phase 5: Frontend Deployment 
- [ ] **5.1** Next.js frontend
  - [ ] Build optimized production
  - [ ] Deploy frontend pods
  - [ ] Configure CDN (CloudFlare)
  - [ ] Setup PWA (Progressive Web App)
  - [ ] Tests frontend performance

#### Phase 6: CI/CD Pipeline 
- [ ] **6.1** GitHub Actions pipelines
  - [ ] Lint & format checks
  - [ ] Unit tests pipeline
  - [ ] Integration tests
  - [ ] Build Docker images
  - [ ] Deploy to staging
  - [ ] Deploy to production (manual approval)
  - [ ] Tests CI/CD flow

#### Phase 7: Monitoring & Logging 
- [ ] **7.1** Observabilité complète
  - [ ] Deploy Prometheus
  - [ ] Deploy Grafana dashboards
  - [ ] Setup ELK Stack
  - [ ] Configure Sentry
  - [ ] Alerting rules (PagerDuty/Opsgenie)
  - [ ] Tests monitoring alerts

#### Phase 8: Security Hardening 
- [ ] **8.1** Sécurité production
  - [ ] Network policies (Calico)
  - [ ] Pod security policies
  - [ ] Secrets management (Vault)
  - [ ] Regular security scans (Trivy)
  - [ ] DDoS protection (CloudFlare)
  - [ ] Penetration testing
  - [ ] Tests sécurité

#### Phase 9: Performance Optimization 
- [ ] **9.1** Optimisations
  - [ ] Database query optimization
  - [ ] API response caching
  - [ ] CDN static assets
  - [ ] Image optimization
  - [ ] Lazy loading frontend
  - [ ] Load testing (K6/JMeter)

#### Phase 10: Production Launch 
- [ ] **10.1** Go-live checklist
  - [ ] Final staging tests
  - [ ] Data migration (si existant)
  - [ ] DNS cutover
  - [ ] Monitoring dashboards active
  - [ ] Support team briefing
  - [ ] Rollback plan ready
  - [ ] Launch! 🚀

---

## 📊 ROADMAP 

### Vue d'Ensemble

```
┌─────────────────────────────────────────────────────────────────────────┐
│                        ROADMAP IA2GOOD 2.0                               │
│                                       │
└─────────────────────────────────────────────────────────────────────────┘

Phase 1: Infrastructure (Semaines 1-9)
├── Shared Services Setup        [████████░░] 
└── Deployment Infrastructure    [████████░░] 

Phase 2: Modules Core (Semaines 10-40)
├── Module 1: IA2GOOD            [░░░░░░░░░░]  (parallèle avec infra)
├── Module 2: Guardian-Agent     [░░░░░░░░░░]  (parallèle)
├── Module 3: EduVerify          [░░░░░░░░░░]  (parallèle)
└── Module 4: MedCare-AI         [░░░░░░░░░░]  (parallèle)

Phase 3: Integration (Semaines 35-40)
├── Inter-module Integration     [░░░░░░░░░░] 
├── End-to-End Testing          [░░░░░░░░░░] 
└── Performance Optimization     [░░░░░░░░░░] 

Phase 4: Launch (Semaines 38-40)
├── Beta Testing                [░░░░░░░░░░] 
├── Production Deployment       [░░░░░░░░░░] 
└── Post-Launch Support         [░░░░░░░░░░] 
```

### Calendrier Détaillé (10 Mois)

#### Q1: Infrastructure & Démarrage 

**Mois 1 (Semaines 1-4)**
```
 Infrastructure Partagée - Authentication & Notifications
├── Setup OAuth2 + JWT
├── Multi-Factor Authentication
├── Push/SMS/Email notifications
└── Tests auth flows

 Infrastructure Partagée - Storage & AI
├── MinIO/S3 setup
├── File upload API
├── AI orchestration layer (LLM router)
└── Cache & fallback logic

Objectif: ✅ Services communs opérationnels
```

****
```
 Infrastructure Partagée - Monitoring & Analytics
├── Prometheus + Grafana
├── Sentry error tracking
├── ELK Stack pour logs
├── Analytics dashboard API
└── Tests monitoring

 Kubernetes Setup
├── Provision cluster
├── Namespaces configuration
├── Network policies
├── DNS & SSL (cert-manager)
└── Tests cluster health

Objectif: ✅ Monitoring opérationnel + K8s ready

🚀 START: Module 1 (IA2GOOD) - Phases 1-2
├── Backend foundation
├── Database schema
└── API basics
```

****
```
 Déploiement Infrastructure + Module 1 continues
├── Deploy PostgreSQL cluster
├── Deploy Redis & MinIO
├── API Gateway (Kong)
├── CI/CD pipeline (GitHub Actions)

PARALLÈLE - Module 1 (IA2GOOD):
├── Cases Management complete
├── AI Classification
├── Geolocation services
└── Tests unitaires

Objectif: ✅ Infra complete + Module 1 ~40% done
```

---

#### Q2: Modules 1 & 2 Development 

****
```
Module 1 (IA2GOOD) - Phases 5-7:
├── Volunteer Management
├── Smart Matching Algorithm
├── Advanced Features (WebSocket, gamification)
└── Tests intégration

🚀 START: Module 2 (Guardian-Agent) - Phases 1-3
├── SOS System core
├── Hazard Detection audio
└── Communication tools (TTS/STT)

Objectif: Module 1 ~70%, Module 2 ~30%
```

****
```
Module 1 (IA2GOOD) - Phases 8-10:
├── Security & Compliance (GDPR)
├── Performance Optimization
├── Testing complet (Unit/Integration/E2E)
└── Documentation technique

Module 2 (Guardian-Agent) - Phases 4-6:
├── Emergency Contacts
├── Frontend Guardian complete
├── Testing & Deployment
└── Tests accessibilité (WCAG AA)

Objectif: ✅ Module 1 COMPLETE, Module 2 ~80%
```

****
```
Module 2 (Guardian-Agent) - Finalisation:
├── Tests E2E complets
├── Load testing
├── Staging deployment
└── Production deployment

✅ MODULE 2 COMPLETE

🚀 START: Module 3 (EduVerify) - Phases 1-3
├── Content Processing (multi-format)
├── Quiz Generation (LLM intégration)
└── Tests génération quiz

🚀 START: Module 4 (MedCare-AI) - Phases 1-2
├── Symptom Analysis (NLP medical)
├── Diagnosis Engine (BioBERT/ClinicalBERT)
└── Tests NLP

Objectif: Module 3 ~25%, Module 4 ~20%
```

---

#### Q3: Modules 3 & 4 Sprint 

****
```
Module 3 (EduVerify) - Phases 4-6:
├── Fact-Checking system
├── Live Lecture Capture
├── Frontend EduVerify complete
├── Analytics & Gamification
└── Tests E2E

Module 4 (MedCare-AI) - Phases 3-5:
├── Lab Results Analysis (OCR)
├── Telemedicine Platform (WebRTC)
├── Prescription System
└── Tests OCR & WebRTC

Objectif: Module 3 ~70%, Module 4 ~50%
```

****
```
Module 3 (EduVerify) - Phases 7 (Finalisation):
├── Testing complet
├── Staging deployment
└── Production deployment

✅ MODULE 3 COMPLETE

Module 4 (MedCare-AI) - Phases 6-8:
├── Frontend MedCare complete
├── Doctor Portal
├── Compliance & Security (HIPAA/GDPR)
└── Encryption données santé

Objectif: Module 4 ~80%
```

****
```
Module 4 (MedCare-AI) - Phases 9-10 (Finalisation):
├── Testing médical (validation par médecins)
├── Beta testing (pilote clinique rurale)
├── Staging deployment
├── Production deployment
└── Medical data backup setup

✅ MODULE 4 COMPLETE

🔗 START: Intégration Inter-Modules
├── Unified navigation
├── Cross-module data sharing
├── Shared analytics dashboard
└── Global search

Objectif: ✅ Tous modules individuels complets + intégration 30%
```

---

#### Q4: Intégration & Launch 

****
```
 Intégration Finale & Testing
├── Integration tests tous modules
├── End-to-End flows complets
├── Performance optimization globale
├── Load testing (10,000+ users)
├── Security audit complet
└── Penetration testing

 Beta Testing
├── Beta avec 100 utilisateurs réels
├── Feedback collection
├── Bug fixes urgents
├── UX adjustments
├── Documentation utilisateur
└── Video tutorials
 Production Launch 🚀
├── Final staging tests
├── Data migration (si nécessaire)
├── DNS cutover (ia2good.com)
├── Monitoring dashboards live
├── Support team training
├── Rollback plan validated
└── 🎉 LAUNCH PRODUCTION!

Post-Launch (Continu):
├── Monitoring 24/7
├── User feedback analysis
├── Performance optimization
├── Feature requests roadmap
└── Monthly releases
```

---

### Ressources Équipe

```
Équipe Recommandée (Flexible selon budget):

Core Team (Minimum):
├── 1x Tech Lead / Architect         
├── 3x Backend Developers            
│   ├── Backend Dev 1: IA2GOOD + Guardian
│   ├── Backend Dev 2: EduVerify
│   └── Backend Dev 3: MedCare + Shared Services
├── 2x Frontend Developers          
│   ├── Frontend Dev 1: IA2GOOD + Guardian
│   └── Frontend Dev 2: EduVerify + MedCare
├── 1x ML Engineer                   
│   └── AI models tous modules
├── 1x DevOps Engineer               
├── 1x QA Engineer                   
└── 1x UX/UI Designer                

Extended Team (Selon besoin):
├── 1x Medical Advisor                - Module 4)
├── 1x Accessibility Expert           - Module 2)
├── 1x Education Specialist           - Module 3)
├── 1x Security Auditor              (Contract, )
└── 1x Technical Writer              

Total: 10-15 personnes selon phase
```

### Budget Estimatif

```
💰 BUDGET TOTAL PROJET 

1. INFRASTRUCTURE (Cloud) - $20,000 - $45,000
   ├── Kubernetes Cluster (GKE/EKS)      : $500-800/mois × 10 = $5,000-8,000
   ├── Database (Managed PostgreSQL)     : $300-500/mois × 10 = $3,000-5,000
   ├── Redis Cluster                     : $100-200/mois × 10 = $1,000-2,000
   ├── Object Storage (S3/MinIO)         : $50-150/mois × 10  = $500-1,500
   ├── CDN (CloudFlare Pro)              : $200/mois × 10     = $2,000
   ├── Monitoring (Datadog/NewRelic)     : $200-400/mois × 10 = $2,000-4,000
   ├── AI APIs (GPT-4, Claude, etc.)     : $500-2000/mois × 10= $5,000-20,000
   └── SSL/DNS/Security                  : $100/mois × 10     = $1,000
   
2. DÉVELOPPEMENT  - Variable selon région
   ├── Tech Lead/Architect ($8K-15K/mois)    : $80,000-150,000
   ├── Backend Devs x3 ($5K-10K/mois)        : $150,000-300,000
   ├── Frontend Devs x2 ($5K-10K/mois)       : $100,000-200,000
   ├── ML Engineer ($6K-12K/mois × 8)        : $48,000-96,000
   ├── DevOps Engineer ($6K-12K/mois)        : $60,000-120,000
   └── QA Engineer ($4K-8K/mois × 8)         : $32,000-64,000
   TOTAL DEV: $470,000-930,000 (selon localisation)

3. OUTILS & SERVICES - $8,000
   ├── GitHub Enterprise                 : $200/mois × 10 = $2,000
   ├── Figma Professional                : $150/mois × 6  = $900
   ├── Testing Tools (BrowserStack, etc.): $300/mois × 8  = $2,400
   ├── Project Management (Jira, etc.)   : $150/mois × 10 = $1,500
   └── Communication (Slack, etc.)       : $100/mois × 10 = $1,000

4. CONSULTANTS & AUDITS - $20,000-40,000
   ├── Medical Advisor (3 mois)          : $5,000-10,000
   ├── Accessibility Expert (2 mois)     : $3,000-6,000
   ├── Education Specialist (2 mois)     : $3,000-6,000
   ├── Security Audit & Penetration Test : $8,000-15,000
   └── Legal (GDPR/HIPAA compliance)     : $3,000-5,000

5. MARKETING & LAUNCH - $15,000-30,000
   ├── Branding & Design                 : $5,000-10,000
   ├── Video Production (tutorials)      : $3,000-6,000
   ├── Beta Testing Program              : $2,000-4,000
   ├── Launch Campaign                   : $3,000-7,000
   └── Documentation & Training          : $2,000-3,000

════════════════════════════════════════════════════════════════
💰 TOTAL BUDGET ESTIMÉ:
   - Infrastructure:          $20,000 - $45,000
   - Développement:           $470,000 - $930,000
   - Outils:                  $8,000
   - Consultants:             $20,000 - $40,000
   - Marketing:               $15,000 - $30,000
   ────────────────────────────────────────────────────────────
   TOTAL:                     $533,000 - $1,053,000 

   💡 Option Bootstrap (réduction coûts):
   - Équipe plus petite (5-6 personnes)
   - Régions salaires plus bas
   - Infra optimisée (cloud credits startup)
   TOTAL BOOTSTRAP:           $200,000 - $400,000
════════════════════════════════════════════════════════════════
```

### KPIs de Succès

```
🎯 PERFORMANCE TARGETS

Technical Performance:
├── API Response Time             : < 200ms (p95)
├── Uptime                        : > 99.9% (43 minutes downtime/month)
├── Database Queries              : < 50ms (p95)
├── Frontend Load Time            : < 2s (3G connection)
├── Concurrent Users              : 10,000+
├── CDN Cache Hit Rate            : > 90%
└── Error Rate                    : < 0.1%

AI Quality Targets:
├── Case Classification (IA2GOOD) : > 95% accuracy
├── Hazard Detection (Guardian)   : > 90% accuracy
├── Quiz Generation (EduVerify)   : > 85% quality (human review)
├── Diagnosis Prelim (MedCare)    : > 80% confidence
├── Fact-Check Accuracy           : > 92%
└── Volunteer Matching Score      : > 85% satisfaction

User Engagement (Post-Launch):
├── Daily Active Users (DAU)      : 5,000+ (Month 3)
├── Monthly Active Users (MAU)    : 20,000+ (Month 6)
├── User Retention (30-day)       : > 40%
├── Case Resolution Time          : < 30 min (moyenne)
├── Volunteer Response Rate       : > 70%
├── Session Duration              : > 8 minutes
└── User Satisfaction (NPS)       : > 50

Business Metrics:
├── New User Signups/day          : 100+ (Month 3)
├── Cases Created/day             : 200+ (Month 6)
├── Volunteers Onboarded/week     : 50+ (Month 6)
├── Healthcare Consultations/day  : 30+ (Month 6)
├── Educational Quizzes/day       : 500+ (Month 6)
└── Community Impact Score        : 80/100 (Month 12)

Security & Compliance:
├── Penetration Test Score        : A+ (no critical vulnerabilities)
├── GDPR Compliance               : 100%
├── HIPAA Compliance (MedCare)    : 100%
├── Data Encryption               : AES-256 (rest + transit)
├── Audit Logs Retention          : 2 years
└── Security Incidents            : 0 critical (target)
```

---

## 🚀 COMMANDES DE DÉVELOPPEMENT
```bash
# Dans iacherie (pas solidaritymap)
cd /path/to/iacherie

# Créer structure ia2good
mkdir -p microservices/ia2good/{api,models,services,tests}
mkdir -p frontend/app/ia2good/{map,cases,volunteers,dashboard,components}

# Créer migrations
alembic revision -m "Add ia2good module tables"

# Installer dépendances supplémentaires (si nécessaire)
pip install geoalchemy2 shapely
npm install @mapbox/mapbox-gl-js
```

### Développement
```bash
# Lancer backend avec ia2good
cd microservices/ia2good
uvicorn api.main:app --reload --port 8001

# Lancer frontend (déjà existant)
cd frontend
npm run dev

# Lancer tests
cd microservices/ia2good
pytest tests/ -v --cov=.

cd frontend
npm run test:e2e
```

### Déploiement
```bash
# Build Docker
docker-compose build ia2good-service

# Deploy K8s
kubectl apply -f k8s/ia2good/

# Monitor
kubectl logs -f deployment/ia2good-service
```

---

## 📊 ESTIMATION RESSOURCES

### Développement
- **Backend Dev**:
- **Frontend Dev**: 
- **AI Integration**: 
- **Testing & QA**: 


### Infrastructure
- **Serveur**: Réutilise infrastructure existante
- **Database**: +50GB pour données solidarity
- **CDN**: Pour photos de cas (+100GB/mois)
- **Mapbox**: Plan Pro (~$250/mois pour 100K requêtes)

### Équipe
- **1 Backend Dev** (Python/FastAPI)
- **1 Frontend Dev** (Next.js/React)
- **1 DevOps** (part-time)
- **1 QA** (part-time)

---

## 🎯 AVANTAGES DE L'INTÉGRATION

### Réutilisation Maximale
- ✅ **100% infrastructure** réutilisée
- ✅ **53 AI agents** disponibles immédiatement
- ✅ **Auth & Users** déjà prêts
- ✅ **Payment** si monétisation future
- ✅ **Monitoring & Analytics** inclus

### Économies
- 💰 **70% réduction** temps de développement
- 💰 **$50K+ économisés** en infrastructure
- 💰 **Zero** coûts d'hébergement additionnels
- 💰 **Déploiement** immédiat avec CI/CD existant

### Synergie
- 🔗 **Users iacherie** peuvent devenir volontaires
- 🔗 **AI agents** partagés entre modules
- 🔗 **Analytics** unifié
- 🔗 **Branding** cohérent

---

## 📝 PROCHAINES ÉTAPES IMMÉDIATES

### 1. Validation du Plan 
- [x] Lire et valider ce document
- [ ] Ajuster si nécessaire
- [ ] Approuver l'approche

### 2. Setup Initial 
- [ ] Créer branche `feature/solidarity-module` dans iacherie
- [ ] Créer structure de dossiers
- [ ] Setup environnement de dev

### 3. Début Développement 
- [ ] Créer modèles database
- [ ] Implémenter première API route
- [ ] Créer première page frontend
- [ ] Test end-to-end basique

---

## 🔗 RESSOURCES

### Documentation iacherie
- API Docs: http://localhost:8000/docs
- Frontend: http://localhost:3001
- Architecture: `/docs/architecture/`

### Technologies Ajoutées
- **Mapbox GL JS**: https://docs.mapbox.com/mapbox-gl-js/
- **PostGIS**: https://postgis.net/docs/
- **GeoAlchemy2**: https://geoalchemy-2.readthedocs.io/

### Références
- PRD SolidarityMap: `/workspaces/solidaritymap/PRD.md`
- README SolidarityMap: `/workspaces/solidaritymap/README.md`

---

**Version**: 1.0  
**Date**: Octobre 2025  
**Auteur**: Fahed Mlaiel  
**Statut**: ✅ Prêt pour implémentation

**🎯 Objectif**: Ajouter IA2GOOD (AI for Good) comme module humanitaire dans iacherie en réutilisant 100% de l'infrastructure existante !

🌍❤️ **IA2GOOD x IA Chérie - AI for Good, Technology for Humanity**

**Domaines**: ia2good.com | ia2good.de | ia2good.info | ia2good.store
