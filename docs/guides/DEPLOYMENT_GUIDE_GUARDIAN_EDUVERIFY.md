# 🚀 Guide de Déploiement - Guardian & EduVerify
## Installation et Configuration Rapide

---

## 📋 Prérequis

### Logiciels Requis
- PostgreSQL 14+ avec extensions PostGIS et uuid-ossp
- Redis 6+
- Python 3.11+
- Node.js 18+
- FFmpeg (pour EduVerify video/audio processing)
- Tesseract OCR (pour EduVerify PDF OCR)

### Comptes API Requis
- **Guardian**:
  - Twilio (SMS pour alertes SOS)
  - Google Cloud (STT/TTS) ou OpenAI Whisper
  
- **EduVerify**:
  - OpenAI (quiz generation, fact-checking)
  - Anthropic Claude (fallback LLM)
  - Google Gemini (optional)

---

## 🗄️ ÉTAPE 1: Configuration Base de Données

### 1.1 Créer la base de données
```bash
# Se connecter à PostgreSQL
sudo -u postgres psql

# Créer la base de données
CREATE DATABASE ia2good;

# Se connecter à la base
\c ia2good;

# Activer les extensions
CREATE EXTENSION IF NOT EXISTS postgis;
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

# Quitter
\q
```

### 1.2 Exécuter les migrations
```bash
cd /path/to/ia2good

# Migration 1: IA2GOOD Core
psql -U postgres -d ia2good -f database/migrations/001_initial_ia2good_schema.sql

# Migration 2: Guardian
psql -U postgres -d ia2good -f database/migrations/002_guardian_schema.sql

# Migration 3: EduVerify
psql -U postgres -d ia2good -f database/migrations/003_eduverify_schema.sql
```

### 1.3 Vérifier les tables
```bash
psql -U postgres -d ia2good -c "\dt"
```

Vous devriez voir:
- 6 tables ia2good_*
- 6 tables guardian_*
- 8 tables eduverify_*

---

## 🛡️ ÉTAPE 2: Déployer Guardian Service

### 2.1 Configurer l'environnement
```bash
cd microservices/guardian-agent

# Copier le template
cp .env.example .env

# Éditer avec vos clés API
nano .env
```

**Variables critiques à configurer**:
```bash
# Database
DATABASE_URL=postgresql://postgres:password@localhost:5432/ia2good

# Twilio SMS (pour SOS)
TWILIO_ACCOUNT_SID=your_account_sid
TWILIO_AUTH_TOKEN=your_auth_token
TWILIO_PHONE_NUMBER=+1234567890

# Google Cloud APIs (ou Whisper)
GOOGLE_CLOUD_API_KEY=your_google_api_key

# JWT
JWT_SECRET_KEY=your-secret-key-change-in-production
```

### 2.2 Installer les dépendances
```bash
pip install -r requirements.txt
```

### 2.3 Lancer le service
```bash
# Mode développement
python main.py

# Mode production avec gunicorn
gunicorn main:app --workers 4 --worker-class uvicorn.workers.UvicornWorker --bind 0.0.0.0:8002
```

Service disponible sur: `http://localhost:8002`

### 2.4 Tester le service
```bash
# Health check
curl http://localhost:8002/health

# Documentation API
# Ouvrir dans navigateur: http://localhost:8002/docs
```

---

## 📚 ÉTAPE 3: Déployer EduVerify Service

### 3.1 Configurer l'environnement
```bash
cd microservices/eduverify

# Copier le template
cp .env.example .env

# Éditer avec vos clés API
nano .env
```

**Variables critiques à configurer**:
```bash
# Database
DATABASE_URL=postgresql://postgres:password@localhost:5432/ia2good

# LLM APIs
OPENAI_API_KEY=your_openai_api_key
ANTHROPIC_API_KEY=your_anthropic_api_key
GOOGLE_API_KEY=your_google_api_key

# Redis
REDIS_URL=redis://localhost:6379/1
CELERY_BROKER_URL=redis://localhost:6379/2

# JWT
JWT_SECRET_KEY=your-secret-key-change-in-production

# Storage (local pour développement)
STORAGE_PROVIDER=local
STORAGE_LOCAL_PATH=./uploads
```

### 3.2 Installer les dépendances
```bash
pip install -r requirements.txt
```

### 3.3 Démarrer Celery (pour async tasks)
```bash
# Dans un terminal séparé
celery -A main worker --loglevel=info
```

### 3.4 Lancer le service
```bash
# Mode développement
python main.py

# Mode production avec gunicorn
gunicorn main:app --workers 4 --worker-class uvicorn.workers.UvicornWorker --bind 0.0.0.0:8003 --timeout 300
```

Service disponible sur: `http://localhost:8003`

### 3.5 Tester le service
```bash
# Health check
curl http://localhost:8003/health

# Documentation API
# Ouvrir dans navigateur: http://localhost:8003/docs
```

---

## 🌐 ÉTAPE 4: Déployer Frontend

### 4.1 Installer les dépendances
```bash
cd /path/to/ia2good
npm install
```

### 4.2 Configurer les API endpoints
```bash
# Créer .env.local
cat > .env.local << EOF
VITE_GUARDIAN_API_URL=http://localhost:8002
VITE_EDUVERIFY_API_URL=http://localhost:8003
VITE_IA2GOOD_API_URL=http://localhost:8001
EOF
```

### 4.3 Lancer le frontend
```bash
# Mode développement
npm run dev

# Mode production
npm run build
npm run preview
```

Frontend disponible sur: `http://localhost:5173`

---

## 🧪 ÉTAPE 5: Exécuter les Tests

### 5.1 Tests Guardian
```bash
cd microservices/guardian-agent

# Tous les tests
pytest tests/ -v

# Tests d'intégration seulement
pytest tests/test_integration.py -v

# Avec coverage
pytest tests/ --cov=. --cov-report=html
```

### 5.2 Tests EduVerify
```bash
cd microservices/eduverify

# Tous les tests
pytest tests/ -v

# Tests d'intégration seulement
pytest tests/test_integration.py -v

# Avec coverage
pytest tests/ --cov=. --cov-report=html
```

### 5.3 Tests Frontend (si configurés)
```bash
cd /path/to/ia2good
npm run test
```

---

## 🐳 ÉTAPE 6: Déploiement Docker (Optionnel)

### 6.1 Construire les images
```bash
# Guardian
docker build -t ia2good/guardian:latest microservices/guardian-agent/

# EduVerify
docker build -t ia2good/eduverify:latest microservices/eduverify/

# Frontend
docker build -t ia2good/frontend:latest .
```

### 6.2 Lancer avec Docker Compose
```bash
# Utiliser le fichier docker-compose.yml existant
docker-compose up -d

# Vérifier les logs
docker-compose logs -f

# Arrêter
docker-compose down
```

---

## 📊 ÉTAPE 7: Monitoring & Santé

### 7.1 Health Checks
```bash
# Guardian
curl http://localhost:8002/health

# EduVerify
curl http://localhost:8003/health
```

### 7.2 Logs
```bash
# Guardian logs
tail -f microservices/guardian-agent/logs/app.log

# EduVerify logs
tail -f microservices/eduverify/logs/app.log

# Celery logs
tail -f microservices/eduverify/logs/celery.log
```

### 7.3 Database Status
```bash
# Vérifier connexions actives
psql -U postgres -d ia2good -c "SELECT count(*) FROM pg_stat_activity;"

# Taille des tables
psql -U postgres -d ia2good -c "SELECT schemaname, tablename, pg_size_pretty(pg_total_relation_size(schemaname||'.'||tablename)) FROM pg_tables WHERE schemaname NOT IN ('pg_catalog', 'information_schema') ORDER BY pg_total_relation_size(schemaname||'.'||tablename) DESC;"
```

---

## 🔒 ÉTAPE 8: Sécurité Production

### 8.1 Variables d'environnement
```bash
# NE JAMAIS commit .env dans Git
echo ".env" >> .gitignore

# Utiliser des secrets managers en production
# - AWS Secrets Manager
# - HashiCorp Vault
# - Azure Key Vault
```

### 8.2 HTTPS/SSL
```bash
# Utiliser un reverse proxy (nginx, traefik)
# Obtenir certificats Let's Encrypt

# Exemple nginx config
server {
    listen 443 ssl http2;
    server_name guardian.ia2good.com;
    
    ssl_certificate /etc/letsencrypt/live/ia2good.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/ia2good.com/privkey.pem;
    
    location / {
        proxy_pass http://localhost:8002;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

### 8.3 Rate Limiting
```bash
# Redis rate limiting déjà configuré dans .env
RATE_LIMIT_PER_MINUTE=60
RATE_LIMIT_PER_HOUR=1000

# Ajouter nginx rate limiting pour sécurité supplémentaire
```

---

## 🚨 Troubleshooting

### Problème: Database connection failed
**Solution**:
```bash
# Vérifier PostgreSQL est démarré
sudo systemctl status postgresql

# Vérifier les credentials dans .env
# Tester connexion
psql -U postgres -d ia2good -c "SELECT 1;"
```

### Problème: Redis connection failed
**Solution**:
```bash
# Démarrer Redis
sudo systemctl start redis

# Tester connexion
redis-cli ping
```

### Problème: Celery tasks not running
**Solution**:
```bash
# Vérifier Celery worker est démarré
ps aux | grep celery

# Redémarrer worker
pkill -f celery
celery -A main worker --loglevel=info
```

### Problème: Module not found
**Solution**:
```bash
# Réinstaller dépendances
pip install -r requirements.txt --force-reinstall

# Vérifier Python path
echo $PYTHONPATH
export PYTHONPATH="${PYTHONPATH}:/path/to/microservices"
```

---

## 📚 Ressources Supplémentaires

### Documentation
- [CHECKLIST_3_MODULES_GUARDIAN_EDUVERIFY.md](CHECKLIST_3_MODULES_GUARDIAN_EDUVERIFY.md)
- [CHECKLIST_3_FINAL_COMPLETION_REPORT.md](CHECKLIST_3_FINAL_COMPLETION_REPORT.md)
- [Guardian README](microservices/guardian-agent/README.md)
- [EduVerify README](microservices/eduverify/README.md)

### API Documentation
- Guardian: http://localhost:8002/docs
- EduVerify: http://localhost:8003/docs

### Tests
- [Guardian Integration Tests](microservices/guardian-agent/tests/test_integration.py)
- [EduVerify Integration Tests](microservices/eduverify/tests/test_integration.py)

---

## ✅ Checklist Déploiement

Avant de considérer le déploiement complet:

- [ ] PostgreSQL configuré avec PostGIS
- [ ] Redis démarré et accessible
- [ ] Toutes les migrations SQL exécutées
- [ ] Variables .env configurées pour Guardian
- [ ] Variables .env configurées pour EduVerify
- [ ] Guardian service démarré (port 8002)
- [ ] EduVerify service démarré (port 8003)
- [ ] Celery worker démarré pour EduVerify
- [ ] Frontend build et démarré (port 5173)
- [ ] Tests Guardian passent (pytest)
- [ ] Tests EduVerify passent (pytest)
- [ ] Health checks réussis pour tous services
- [ ] Logs accessibles et sans erreurs critiques
- [ ] HTTPS/SSL configuré (production)
- [ ] Backups database configurés (production)
- [ ] Monitoring configuré (production)

---

**Document créé le**: January 2025  
**Version**: 1.0  
**Status**: ✅ Ready for Use
