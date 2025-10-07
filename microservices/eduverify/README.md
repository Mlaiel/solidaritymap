# EduVerify Interactive Microservice

Plateforme éducative IA avec quiz génération, fact-checking, et support 100+ langues.

## 🎯 Fonctionnalités

### 1. Content Processing Multi-Format 📄
- **Text**: Texte direct, validation longueur
- **PDF**: Extraction texte + OCR pour scannés
- **Video**: Extraction audio + transcription (Whisper)
- **Audio**: Transcription temps réel
- **URL**: Web scraping + extraction contenu principal
- **Analyse IA**: Topics, concepts clés, niveau académique, difficulté

### 2. Quiz Generation Automatique 📝
- Génération via LLM (GPT-4, Claude, Gemini)
- Types de questions:
  - QCM (choix multiples avec distracteurs intelligents)
  - Vrai/Faux
  - Questions ouvertes
- Adaptation difficulté selon historique utilisateur
- Explications détaillées pour chaque réponse
- Qualité >85% (validation automatique)

### 3. Fact-Checking Temps Réel ✅
- Vérification affirmations factuelles
- Recherche sources fiables (académiques, gouvernementaux)
- Classification: true, mostly_true, half_true, mostly_false, false, unverified
- Score de confiance (>92% précision cible)
- Explications corrections avec références
- Mode live lecture (<3s latency)

### 4. Support 100+ Langues 🌍
- Détection automatique langue + dialecte
- Européennes: fr, en, de, es, it, pt, nl, etc.
- Asiatiques: zh, ja, ko, ar, hi, etc.
- Africaines: sw, ha, yo, etc.
- Dialectes régionaux (ex: Français France/Québec/Afrique)

### 5. Live Lecture Capture 🎤
- Enregistrement audio continu
- Transcription temps réel (<3s latency)
- Fact-checking automatique pendant cours
- Alertes instantanées si erreurs détectées
- Rapport post-session complet

### 6. Explications Professionnelles 🎓
- Niveau universitaire (undergraduate, graduate, doctorate)
- Explications simplifiées avec analogies
- Exemples concrets
- Références bibliographiques

## 📋 API Endpoints (Planned)

### Content Management
- `POST /eduverify/content/upload` - Upload contenu
- `POST /eduverify/content/live-capture` - Démarrer capture live
- `GET /eduverify/content/{id}` - Détails contenu
- `GET /eduverify/content` - Liste contenus

### Quiz Generation
- `POST /eduverify/quizzes/generate` - Générer quiz
- `GET /eduverify/quizzes` - Liste quiz
- `GET /eduverify/quizzes/{id}` - Détails quiz
- `POST /eduverify/quizzes/{id}/submit` - Soumettre réponses
- `GET /eduverify/quizzes/{id}/results` - Résultats

### Fact-Checking
- `POST /eduverify/fact-check` - Vérifier faits
- `GET /eduverify/fact-check/{id}` - Résultat fact-check

### Professional Explanations
- `POST /eduverify/explanations/generate` - Générer explication
- `GET /eduverify/explanations/{id}` - Détails explication

### Analytics
- `GET /eduverify/analytics/user` - Statistiques utilisateur
- `GET /eduverify/analytics/quiz/{id}` - Statistiques quiz

## 🚀 Installation

### 1. Installer les dépendances
```bash
pip install -r requirements.txt

# Télécharger modèles spaCy (pour NLP)
python -m spacy download fr_core_news_lg
python -m spacy download en_core_web_lg
```

### 2. Configuration
Créer un fichier `.env`:
```env
DATABASE_URL=postgresql://user:password@localhost:5432/ia2good
SECRET_KEY=your-secret-key-here
OPENAI_API_KEY=your-openai-key
ANTHROPIC_API_KEY=your-anthropic-key
GOOGLE_GEMINI_API_KEY=your-gemini-key
UPLOAD_FOLDER=/tmp/uploads
```

### 3. Créer la base de données
```bash
psql -U postgres -d ia2good -f schema.sql
```

### 4. Lancer le serveur
```bash
# Mode développement
uvicorn main:app --reload --port 8002

# Mode production
uvicorn main:app --host 0.0.0.0 --port 8002 --workers 4
```

### 5. Accéder à la documentation
- Swagger UI: http://localhost:8002/docs
- ReDoc: http://localhost:8002/redoc

## 🧪 Tests

```bash
# Tous les tests
pytest

# Avec couverture
pytest --cov=. --cov-report=html

# Tests spécifiques
pytest tests/test_content_processing.py
pytest tests/test_quiz_generation.py
pytest tests/test_fact_checking.py
```

## 🏗️ Architecture

```
eduverify/
├── main.py                     # FastAPI application
├── config.py                   # Configuration
├── schema.sql                  # Database schema
├── api/
│   └── routes/
│       ├── content.py         # Content endpoints
│       ├── quizzes.py         # Quiz endpoints
│       ├── fact_checking.py   # Fact-check endpoints
│       ├── explanations.py    # Explanation endpoints
│       └── analytics.py       # Analytics endpoints
├── models/
│   ├── content.py            # Content models
│   ├── quiz.py               # Quiz models
│   ├── user_progress.py      # Progress models
│   └── fact_check.py         # Fact-check models
├── services/
│   ├── content_processor.py   # Multi-format processing
│   ├── quiz_generator.py      # Quiz generation (LLM)
│   ├── fact_checker.py        # Fact verification (AI)
│   └── language_adapter.py    # 100+ languages support
├── ml_models/
│   ├── quiz_generation_prompts.json
│   └── fact_check_model.pkl
└── tests/
```

## 🤖 LLM Integration

### Quiz Generation
- **Primary**: OpenAI GPT-4 Turbo
- **Fallback**: Anthropic Claude 3, Google Gemini Pro
- **Prompt Engineering**: Structured prompts for consistent quality
- **Validation**: Automated quality checks (>85% threshold)

### Fact-Checking
- **Claim Extraction**: NLP with spaCy
- **Source Search**: Google Search API + Wikipedia
- **Analysis**: LLM-powered with source validation
- **Confidence**: Calculated from source credibility + LLM confidence

## 📊 Quality Metrics

### Quiz Generation
- **Quality Target**: >85% (validated by review model)
- **Coverage**: Diverse questions covering all topics
- **Difficulty**: Adaptive based on user performance

### Fact-Checking
- **Precision Target**: >92%
- **Latency**: <3s for live fact-checking
- **Sources**: Minimum 2 reliable sources per fact

### Content Processing
- **Languages**: 100+ supported
- **Formats**: TEXT, PDF, VIDEO, AUDIO, URL
- **Accuracy**: >95% transcription accuracy (Whisper)

## 🔒 Sécurité

- Authentification JWT
- HTTPS obligatoire en production
- Rate limiting sur les endpoints
- Validation des entrées (Pydantic)
- Sanitization uploads (scan malware)
- Chiffrement données personnelles

## 🌍 Déploiement

### Docker
```bash
docker build -t eduverify .
docker run -p 8002:8002 --env-file .env eduverify
```

### Kubernetes
```bash
kubectl apply -f k8s/eduverify-deployment.yaml
```

## 📝 License

MIT

## 👥 Contributeurs

- IA2GOOD Team

## 📞 Support

Pour toute question ou bug: support@ia2good.com
