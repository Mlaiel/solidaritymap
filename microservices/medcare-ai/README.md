# MedCare-AI Microservice

Télémédecine & Diagnostic IA - Module de santé intelligent pour la plateforme iacherie.

## 🎯 Fonctionnalités

### Phase 1-2: Analyse de Symptômes ✅
- **Questionnaire guidé**: Questions dynamiques basées sur les réponses
- **Diagnostic IA**: Classification ML avec niveau de confiance
- **Calcul d'urgence**: emergency, urgent, routine, monitor
- **Recommandations**: Actions à prendre basées sur le diagnostic

### Phase 3: Analyse d'Images Médicales ✅
- **Dermatologie**: Analyse conditions cutanées (eczéma, psoriasis, mélanome)
- **Radiologie**: Analyse radiographies thoraciques (pneumonie, fractures)
- **CNN pré-entraînés**: ResNet50 pour classification d'images

### Phase 4: Télémédecine ✅
- **Matching médecin-patient**: Algorithme basé sur spécialité, disponibilité, langue
- **Vidéo consultations**: WebRTC pour appels vidéo temps réel
- **Salle d'attente virtuelle**: Gestion de files d'attente
- **Temps d'attente estimé**: < 5 minutes pour consultations routines

### Phase 5: Prescriptions Électroniques ✅
- **Création d'ordonnances**: Format structuré avec signature électronique
- **Validation médicamenteuse**: Détection interactions et allergies
- **QR codes**: Vérification par pharmacies
- **Génération PDF**: Téléchargement/impression

## 🚀 Installation

### Prérequis
- Python 3.11+
- PostgreSQL 14+
- Redis (optionnel, pour cache)

### Installation locale

```bash
cd microservices/medcare-ai

# Créer environnement virtuel
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows

# Installer dépendances
pip install -r requirements.txt

# Configuration
cp .env.example .env
# Éditer .env avec vos paramètres

# Setup base de données
python database_setup.py

# Démarrer le service
uvicorn main:app --reload --port 8004
```

### Installation Docker

```bash
# Build image
docker build -t medcare-ai:latest .

# Run container
docker run -d \
  -p 8004:8004 \
  -e DATABASE_URL="postgresql://user:pass@host:5432/db" \
  --name medcare-ai \
  medcare-ai:latest
```

## 📚 API Documentation

Une fois le service démarré, accédez à:
- **Swagger UI**: http://localhost:8004/docs
- **ReDoc**: http://localhost:8004/redoc

### Endpoints Principaux

#### Analyse de Symptômes
```bash
POST /api/medcare/symptoms/analyze
{
  "symptoms": {
    "description": "mal de tête sévère avec nausées"
  },
  "severity": 7,
  "duration_hours": 24
}
```

#### Analyse d'Image
```bash
POST /api/medcare/image/analyze
Content-Type: multipart/form-data
- image: [fichier image]
- image_type: "skin" ou "xray"
```

#### Demander Consultation
```bash
POST /api/medcare/consultations/request
{
  "type": "video",
  "notes": "Patient avec douleurs abdominales"
}
```

#### Créer Prescription
```bash
POST /api/medcare/prescriptions
{
  "patient_id": "uuid",
  "medications": [
    {
      "name": "Amoxicillin",
      "dosage": "500mg",
      "frequency": "3 times daily",
      "duration": "7 days"
    }
  ],
  "instructions": "Take with food",
  "valid_until": "2024-12-31"
}
```

## 🧪 Tests

```bash
# Installer dépendances de test
pip install pytest pytest-asyncio

# Lancer tous les tests
pytest

# Tests avec coverage
pytest --cov=. --cov-report=html

# Tests spécifiques
pytest tests/test_symptom_analyzer.py
pytest tests/test_prescription_service.py
pytest tests/test_doctor_matching.py
```

## 📁 Structure du Projet

```
medcare-ai/
├── main.py                    # Application FastAPI
├── config.py                  # Configuration
├── requirements.txt           # Dépendances Python
├── Dockerfile                 # Container Docker
├── database_setup.py          # Migrations DB
├── api/
│   └── routes/
│       ├── symptoms.py        # Routes analyse symptômes
│       ├── consultations.py   # Routes télémédecine
│       ├── prescriptions.py   # Routes prescriptions
│       └── image_analysis.py  # Routes analyse images
├── models/
│   ├── database.py           # Models SQLAlchemy
│   └── schemas.py            # Models Pydantic
├── services/
│   ├── symptom_analyzer.py   # Service analyse symptômes
│   ├── image_analyzer.py     # Service analyse images
│   ├── prescription_service.py # Service prescriptions
│   └── doctor_matching.py    # Service matching médecins
├── ml_models/                # Modèles ML (à ajouter)
│   ├── symptom_classifier.pkl
│   ├── skin_condition_model.h5
│   └── xray_analyzer.h5
└── tests/                    # Tests unitaires
    ├── test_symptom_analyzer.py
    ├── test_prescription_service.py
    └── test_doctor_matching.py
```

## 🔐 Sécurité

- **HIPAA Compliance**: Chiffrement données santé
- **GDPR**: Consentement et droit à l'oubli
- **JWT Authentication**: Tokens pour API
- **Rate Limiting**: Protection contre abus
- **Audit Logs**: Traçabilité des actions

## 🚀 Déploiement Production

### Kubernetes

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: medcare-ai
spec:
  replicas: 3
  selector:
    matchLabels:
      app: medcare-ai
  template:
    metadata:
      labels:
        app: medcare-ai
    spec:
      containers:
      - name: medcare-ai
        image: medcare-ai:latest
        ports:
        - containerPort: 8004
        env:
        - name: DATABASE_URL
          valueFrom:
            secretKeyRef:
              name: medcare-secrets
              key: database-url
```

## 📊 Monitoring

- **Prometheus**: Métriques performance
- **Grafana**: Dashboards visuels
- **Sentry**: Error tracking
- **Health checks**: `/health` endpoint

## 🤝 Contribution

1. Fork le projet
2. Créer une branche feature (`git checkout -b feature/AmazingFeature`)
3. Commit changements (`git commit -m 'Add AmazingFeature'`)
4. Push vers branche (`git push origin feature/AmazingFeature`)
5. Ouvrir Pull Request

## 📝 Licence

MIT License - voir [LICENSE](../../LICENSE)

## 👥 Équipe

- **Backend**: FastAPI + SQLAlchemy
- **ML/AI**: TensorFlow + scikit-learn
- **WebRTC**: Twilio Video / Jitsi Meet
- **Database**: PostgreSQL avec PostGIS

## 🆘 Support

Pour questions ou problèmes:
- 📧 Email: support@iacherie.com
- 💬 Discord: [iacherie community]
- 📝 Issues: GitHub Issues

---

**Version**: 1.0.0  
**Status**: ✅ Phases 1-5 complètes  
**Next**: Phase 6 Frontend Integration
