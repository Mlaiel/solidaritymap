# Guardian-Agent Microservice

Module d'accessibilité et de protection pour personnes sourdes et malentendantes.

## 🎯 Fonctionnalités

### 1. Système SOS d'Urgence 🆘
- Déclenchement manuel ou automatique (détection de chute)
- Countdown configurable (5-30 secondes) avec possibilité d'annulation
- Dispatch automatique vers contacts d'urgence (SMS + notifications push)
- Partage de localisation GPS en temps réel
- Historique des alertes

### 2. Détection de Dangers Audio 🎧
- Analyse audio en temps réel via IA (CNN + RNN)
- Détection de:
  - Klaxons de véhicules
  - Sirènes (ambulance, police, pompiers)
  - Alarmes
  - Bris de verre
  - Cris
  - Coups à la porte
  - Sonneries téléphone
- Alertes visuelles (flash écran) + haptiques (vibrations)
- Niveaux d'urgence: HIGH/MEDIUM/LOW
- Feedback utilisateur pour améliorer le modèle

### 3. Communication Assistée 💬
- **Speech-to-Text**: Transcription audio → texte en temps réel
- **Text-to-Speech**: Synthèse vocale pour permettre aux sourds de "parler"
- **Traduction**: Communication multilingue
- Support 100+ langues
- Historique des conversations

### 4. Interface 100% Accessible ♿
- Conforme WCAG 2.1 AA/AAA
- Mode haute visibilité (contraste maximum)
- Support complet clavier et lecteurs d'écran
- Aucune dépendance aux alertes audio
- Alternatives visuelles et haptiques pour tout

## 📋 API Endpoints

### SOS Emergency
- `POST /guardian/sos/trigger` - Déclencher SOS
- `PUT /guardian/sos/{id}/cancel` - Annuler SOS
- `GET /guardian/sos/status` - État SOS actuel
- `PUT /guardian/sos/{id}/resolve` - Marquer résolu
- `GET /guardian/sos/history` - Historique

### Hazard Detection
- `POST /guardian/hazards/detect` - Analyser audio
- `GET /guardian/hazards/history` - Historique détections
- `PUT /guardian/hazards/{id}/feedback` - Fournir feedback
- `GET /guardian/hazards/statistics` - Statistiques

### Communication
- `POST /guardian/communication/speech-to-text` - Transcription
- `POST /guardian/communication/text-to-speech` - Synthèse vocale
- `POST /guardian/communication/translate` - Traduction
- `GET /guardian/communication/history` - Historique

## 🚀 Installation

### 1. Installer les dépendances
```bash
pip install -r requirements.txt
```

### 2. Configuration
Créer un fichier `.env`:
```env
DATABASE_URL=postgresql://user:password@localhost:5432/ia2good
SECRET_KEY=your-secret-key-here
OPENAI_API_KEY=your-openai-key
GOOGLE_SPEECH_API_KEY=your-google-key
TWILIO_ACCOUNT_SID=your-twilio-sid
TWILIO_AUTH_TOKEN=your-twilio-token
TWILIO_PHONE_NUMBER=your-phone-number
```

### 3. Créer la base de données
```bash
psql -U postgres -d ia2good -f schema.sql
```

### 4. Lancer le serveur
```bash
# Mode développement
uvicorn main:app --reload --port 8001

# Mode production
uvicorn main:app --host 0.0.0.0 --port 8001 --workers 4
```

### 5. Accéder à la documentation
- Swagger UI: http://localhost:8001/docs
- ReDoc: http://localhost:8001/redoc

## 🧪 Tests

```bash
# Tous les tests
pytest

# Avec couverture
pytest --cov=. --cov-report=html

# Tests spécifiques
pytest tests/test_sos.py
pytest tests/test_hazards.py
pytest tests/test_communication.py
```

## 🏗️ Architecture

```
guardian-agent/
├── main.py                     # FastAPI application
├── config.py                   # Configuration
├── schema.sql                  # Database schema
├── api/
│   └── routes/
│       ├── sos.py             # SOS endpoints
│       ├── hazards.py         # Hazard detection endpoints
│       └── communication.py   # Communication endpoints
├── models/
│   ├── sos_alert.py          # SOS models
│   ├── hazard_detection.py   # Hazard models
│   ├── accessibility_profile.py
│   └── communication.py
├── services/
│   ├── emergency_dispatcher.py  # SOS logic
│   ├── audio_analyzer.py        # ML audio analysis
│   └── speech_processor.py      # STT/TTS/Translation
├── ml_models/
│   ├── hazard_detection_model.pkl
│   └── sound_classifier.pkl
└── tests/
```

## 🤖 Modèle ML

### Entraînement
Le modèle de détection utilise:
- **Architecture**: CNN (Conv1D) + LSTM
- **Dataset**: Urban Sound 8K + ESC-50 + Custom sounds
- **Features**: MFCC (Mel-Frequency Cepstral Coefficients)
- **Classes**: 8 types de dangers
- **Accuracy cible**: >90%

### Amélioration continue
Le feedback utilisateur est utilisé pour:
- Identifier les faux positifs
- Détecter les sons manqués
- Ajuster les seuils de confiance
- Réentraîner périodiquement

## 🔒 Sécurité

- Authentification JWT
- HTTPS obligatoire en production
- Rate limiting sur les endpoints
- Validation des entrées (Pydantic)
- Pas de stockage de données audio sensibles (optionnel)
- Chiffrement des données personnelles (contacts, localisation)

## 📊 Monitoring

- Health check: `GET /health`
- Métriques Prometheus disponibles
- Logs structurés
- Intégration Sentry pour error tracking

## 🌍 Déploiement

### Docker
```bash
docker build -t guardian-agent .
docker run -p 8001:8001 --env-file .env guardian-agent
```

### Kubernetes
```bash
kubectl apply -f k8s/guardian-deployment.yaml
```

## 📝 License

MIT

## 👥 Contributeurs

- IA2GOOD Team

## 📞 Support

Pour toute question ou bug: support@ia2good.com
