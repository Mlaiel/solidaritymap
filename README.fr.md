# IA2GOOD - L'IA au Service du Bien 🌍🤖❤️

> **Version 1.0.0** | ✅ **Prêt pour la Production** | [🇬🇧 English](README.en.md) | [🇩🇪 Deutsch](README.de.md) | [🇸🇦 العربية](README.ar.md)

*Plateforme humanitaire basée sur l'IA qui connecte ceux qui ont besoin d'aide avec ceux qui peuvent la fournir - propulsée par l'intelligence artificielle pour un impact maximal.*

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![Version](https://img.shields.io/badge/version-1.0.0-green.svg)](https://github.com/Mlaiel/ia2good/releases)
[![Docker](https://img.shields.io/badge/docker-ready-blue.svg)](https://github.com/Mlaiel/ia2good)
[![Statut](https://img.shields.io/badge/statut-production-success.svg)](PRODUCTION_STATUS.md)

---

## 🎯 Mission

**IA2GOOD** est une plateforme humanitaire open-source qui transforme la compassion en action. Nous exploitons l'intelligence artificielle pour :

- 🔍 **Identifier & Classifier** les cas humanitaires (aide aux sans-abri, sauvetage d'animaux, situations d'urgence)
- 🤝 **Matcher les Bénévoles** intelligemment avec les cas selon leurs compétences, localisation et disponibilité
- 📍 **Géolocaliser les Besoins** en temps réel avec cartographie avancée et PostGIS
- 📊 **Suivre l'Impact** avec des analyses et rapports complets
- 🚨 **Notifier Instantanément** les bénévoles proches qui peuvent apporter une aide immédiate
- 🌐 **Opérer Globalement** avec support multilingue (100+ langues via intégration IACherie)

Construite sur les principes de **dignité**, **respect** et **inclusivité**, IA2GOOD comble le fossé entre ceux qui ont besoin d'aide et ceux qui veulent aider, favorisant des communautés où personne - humain ou animal - n'est laissé pour compte.

---

## 🌟 Modules de la Plateforme

### 1️⃣ IA2GOOD - Gestion des Bénévoles
**Port: 8001** | [Documentation API](http://localhost:8001/docs)

- 🤝 Création et gestion de profils bénévoles
- 📍 Requêtes géospatiales PostGIS (trouver bénévoles à proximité)
- 🎯 Matching intelligent cas-bénévole
- 📊 Filtrage par compétences & langues
- ⭐ Système de score de fiabilité
- 📈 Tableau de bord analytique en temps réel

### 2️⃣ EduVerify - Vérification Éducative
**Port: 8002** | [Documentation API](http://localhost:8002/docs)

- 📚 Upload de contenu éducatif vers S3/MinIO
- ✅ **Fact-checking réel** (APIs DuckDuckGo + Wikipedia)
- 🧠 Génération de quiz par IA (OpenAI GPT-4o-mini)
- 📊 Analytics avec vraies données PostgreSQL
- 🌐 Support multilingue (100+ langues)
- 💬 Système de chatroom en temps réel (WebSocket)

### 3️⃣ MedCare-AI - Assistance Médicale
**Port: 8003** | [Documentation API](http://localhost:8003/docs)

- 🏥 Vérificateur de symptômes par IA
- 🩺 Assistance au diagnostic
- 📋 Gestion des consultations
- 📄 Upload & analyse de documents médicaux
- 💊 Gestion des ordonnances
- 🎥 Télémédecine WebRTC (consultations vidéo)

---

## 🚀 Démarrage Rapide (5 Minutes)

### Prérequis
- **Docker** 20.10+ & **Docker Compose** 2.0+
- **8GB RAM** minimum
- **20GB disque** d'espace

### Installation

```bash
# 1. Cloner le dépôt
git clone https://github.com/Mlaiel/ia2good.git
cd ia2good

# 2. Créer le fichier d'environnement
cat > .env << 'EOF'
DATABASE_URL=postgresql://ia2good:ia2good_password@postgres:5432/ia2good
REDIS_URL=redis://redis:6379/0
S3_ENDPOINT_URL=http://minio:9000
S3_ACCESS_KEY=minioadmin
S3_SECRET_KEY=minioadmin123
SECRET_KEY=changez-ceci-en-production
EOF

# 3. Démarrer tous les services
docker-compose up -d

# 4. Créer les buckets S3
docker exec ia2good-minio mc alias set myminio http://localhost:9000 minioadmin minioadmin123
docker exec ia2good-minio mc mb myminio/eduverify-content
docker exec ia2good-minio mc mb myminio/ia2good-media

# 5. Vérifier la santé des services
curl http://localhost:8001/health  # IA2GOOD
curl http://localhost:8002/health  # EduVerify
curl http://localhost:8003/health  # MedCare
```

### Accéder aux Services

| Service | URL | Description |
|---------|-----|-------------|
| **API IA2GOOD** | http://localhost:8001/docs | Gestion des bénévoles |
| **API EduVerify** | http://localhost:8002/docs | Vérification éducative |
| **API MedCare** | http://localhost:8003/docs | Assistance médicale |
| **Console MinIO** | http://localhost:9001 | Stockage S3 (minioadmin/minioadmin123) |
| **Frontend** | http://localhost:5173 | Interface web |

---

## 🏗️ Architecture

### Infrastructure (6 Services)

```
┌─────────────────────────────────────────────────────┐
│              Plateforme IA2GOOD                     │
├─────────────────────────────────────────────────────┤
│                                                     │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────┐ │
│  │  PostgreSQL  │  │    Redis     │  │  MinIO   │ │
│  │   + PostGIS  │  │   Cache      │  │  (S3)    │ │
│  │   port 5432  │  │  port 6379   │  │ port 9000│ │
│  └──────────────┘  └──────────────┘  └──────────┘ │
│                                                     │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────┐ │
│  │  API IA2GOOD │  │ API EduVerify│  │ MedCare  │ │
│  │   port 8001  │  │  port 8002   │  │port 8003 │ │
│  └──────────────┘  └──────────────┘  └──────────┘ │
│                                                     │
└─────────────────────────────────────────────────────┘
```

### Stack Technologique

**Backend:**
- FastAPI (Python 3.11+)
- SQLAlchemy ORM + GeoAlchemy2
- PostgreSQL 15 + PostGIS 3.3
- Redis 7 (mise en cache)
- MinIO (stockage compatible S3)

**Frontend:**
- React 18 + TypeScript
- Système de build Vite
- Tailwind CSS + shadcn/ui
- Mapbox GL JS

**IA/ML:**
- OpenAI GPT-4o-mini (génération de quiz)
- API DuckDuckGo (fact-checking)
- API Wikipedia (sources fiables)
- spaCy (traitement NLP)

**Infrastructure:**
- Docker + Docker Compose
- Prêt pour Kubernetes
- Prometheus + Grafana (monitoring)

---

## 🧪 Tests & Validation

### Résultats des Tests E2E ✅

| Catégorie de Test | Statut | Détails |
|-------------------|--------|---------|
| **Infrastructure** | ✅ 6/6 | Tous les services opérationnels |
| **Endpoints API** | ✅ 100+ | Documentés avec Swagger |
| **Base de données** | ✅ 15+ tables | PostgreSQL + PostGIS |
| **Uploads S3** | ✅ 3/3 | MinIO fonctionnel |
| **Fact-Checking** | ✅ 4/4 | Sources Wikipedia réelles |
| **Analytics** | ✅ Données réelles | Requêtes PostgreSQL |

**Rapport de Test**: [E2E_TEST_RESULTS.md](docs/reports/E2E_TEST_RESULTS.md)

### Exécuter les Tests

```bash
# Vérifications de santé
curl http://localhost:8001/health
curl http://localhost:8002/health
curl http://localhost:8003/health

# Exécuter la suite de tests E2E
bash scripts/tests/test_e2e_production.sh

# Voir la documentation des tests
cat docs/reports/E2E_TEST_RESULTS.md
```

---

## 📚 Documentation

### Liens Rapides

- 📖 [**Guide de Démarrage**](QUICKSTART.md) - Configuration en 5 minutes
- 🚀 [**Statut de Production**](PRODUCTION_STATUS.md) - État du système
- ✅ [**Rapport de Validation**](VALIDATION_FINALE.md) - Validation finale
- 🧪 [**Résultats Tests E2E**](docs/reports/E2E_TEST_RESULTS.md) - Rapport de tests
- 🏗️ [**Architecture**](docs/architecture/) - Architecture système
- 📘 [**Documentation API**](http://localhost:8001/docs) - Interface Swagger

### Documentation des Modules

- [Backend IA2GOOD](microservices/ia2good/README.md)
- [Backend EduVerify](microservices/eduverify/README.md)
- [Backend MedCare](microservices/medcare-ai/README.md)
- [Guide Utilisateur MedCare](microservices/medcare-ai/USER_GUIDE.md)

---

## 🔧 Configuration

### Variables d'Environnement

```bash
# Base de données
DATABASE_URL=postgresql://ia2good:ia2good_password@postgres:5432/ia2good

# Redis
REDIS_URL=redis://redis:6379/0

# S3/MinIO
S3_ENDPOINT_URL=http://minio:9000
S3_ACCESS_KEY=minioadmin
S3_SECRET_KEY=minioadmin123
S3_BUCKET_NAME=eduverify-content

# Sécurité
SECRET_KEY=votre-clé-secrète-à-changer-en-production
JWT_ALGORITHM=HS256

# APIs Externes (Optionnel)
OPENAI_API_KEY=sk-...  # Pour génération de quiz avancée
```

### Commandes Docker

```bash
# Démarrer tous les services
docker-compose up -d

# Arrêter tous les services
docker-compose down

# Voir les logs
docker-compose logs -f [nom-service]

# Redémarrer un service
docker-compose restart [nom-service]

# Accéder à la base de données
docker exec -it ia2good-postgres psql -U ia2good -d ia2good
```

---

## 🎯 Fonctionnalités Clés

### ✅ Implémentations Réelles (Zéro Mock)

| Fonctionnalité | Implémentation | Statut |
|----------------|----------------|--------|
| **Fact-Checking** | APIs DuckDuckGo + Wikipedia | ✅ Réel |
| **Stockage S3** | MinIO avec boto3 | ✅ Réel |
| **Base de données** | PostgreSQL 15 + PostGIS | ✅ Réel |
| **Cache** | Redis 7-alpine | ✅ Réel |
| **Analytics** | Requêtes SQL avec agrégations | ✅ Réel |
| **Géolocalisation** | Requêtes spatiales PostGIS | ✅ Réel |
| **Génération Quiz** | OpenAI GPT-4o-mini | ✅ Réel |
| **WebRTC** | Serveur de signaling (télémédecine) | ✅ Réel |

### 🧠 Fonctionnalités Propulsées par l'IA

- **Matching Intelligent**: Basé sur compétences + localisation + disponibilité
- **Classification de Cas**: Détection d'urgence par NLP
- **Fact-Checking**: Vérification en temps réel avec 2+ sources
- **Génération de Quiz**: Quiz éducatifs générés par IA
- **Analyse Symptômes**: Assistance médicale par IA
- **Traduction Auto**: Support de 100+ langues (IACherie)

---

## 🤝 Contribuer

Nous accueillons les contributions ! Voir [CONTRIBUTING.md](CONTRIBUTING.md) pour les directives.

### Workflow de Développement

1. Forker le dépôt
2. Créer une branche: `git checkout -b feature/fonctionnalite-incroyable`
3. Commiter les changements: `git commit -m 'Ajouter fonctionnalité incroyable'`
4. Pousser vers la branche: `git push origin feature/fonctionnalite-incroyable`
5. Ouvrir une Pull Request

---

## 📊 Statut de Production

**Version**: 1.0.0  
**Statut**: ✅ **PRÊT POUR LA PRODUCTION**  
**Dernière Mise à Jour**: 2025-10-11

### Métriques

| Métrique | Valeur | Statut |
|----------|--------|--------|
| Services Actifs | 6/6 | ✅ 100% |
| Vérifications Santé | 6/6 PASS | ✅ 100% |
| Endpoints API | 100+ | ✅ Documentés |
| Tables BDD | 15+ | ✅ Opérationnelles |
| Uploads S3 | 3/3 | ✅ Succès |
| Fact-Checks | 4/4 | ✅ Sources réelles |
| Mocks | 0 | ✅ 100% réel |

**Rapport Complet**: [PRODUCTION_STATUS.md](PRODUCTION_STATUS.md)

---

## 🛡️ Sécurité

- 🔐 Authentification JWT
- 🔒 Hachage de mot de passe (bcrypt)
- 🛡️ Prévention injection SQL (ORM)
- 🔑 Variables d'environnement pour secrets
- 🌐 CORS configuré
- ✅ Validation des entrées (Pydantic)

Voir [SECURITY.md](SECURITY.md) pour signaler des vulnérabilités.

---

## 📄 Licence

**Licence MIT** - Voir [LICENSE](LICENSE) pour les détails.

Open-source et gratuit pour usage humanitaire.

---

## 🙏 Remerciements

Construit avec ❤️ par la communauté open-source.

Remerciements spéciaux à :
- Contributeurs et bénévoles du monde entier
- Chercheurs en IA/ML faisant progresser la tech humanitaire
- Communautés nous faisant confiance pour aider leurs voisins
- Projets open-source sur lesquels nous nous appuyons

---

## 🌐 Support Multilingue

Ce README est disponible en :
- 🇬🇧 [**English**](README.en.md)
- 🇫🇷 **Français** (ce fichier)
- 🇩🇪 [**Deutsch**](README.de.md)
- 🇸🇦 [**العربية**](README.ar.md)

---

## 📞 Support & Contact

- **Documentation**: [/docs](docs/)
- **Issues**: [GitHub Issues](https://github.com/Mlaiel/ia2good/issues)
- **Discussions**: [GitHub Discussions](https://github.com/Mlaiel/ia2good/discussions)

---

**Ensemble, nous utilisons l'IA pour créer un monde plus compatissant. 🌍🤖❤️**

*"La technologie au service de l'humanité"*
