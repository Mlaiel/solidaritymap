# 🧪 GUIDE DE TEST LOCAL - Ce qui fonctionne SANS API externe

## ✅ Ce qui marche **MAINTENANT** sans configuration externe

### 🎯 Frontend React (Interface Utilisateur)

**Déjà fonctionnel et testable** :

#### 1. **IA2GOOD Module** (Solidarité) ✅
```bash
# Démarrer le frontend
npm install
npm run dev
# → Ouvrir http://localhost:5173
```

**Fonctionnalités testables :**
- ✅ **Signaler un cas** (Report Case)
  - Formulaire complet
  - Upload photo (local)
  - Géolocalisation navigateur
  - Catégories (SDF, Animaux, Urgence)
  - Description et urgence
  
- ✅ **Liste des cas**
  - Affichage carte/liste
  - Filtres par type/statut
  - Tri par urgence/date
  - Détails de chaque cas
  
- ✅ **Dashboard volontaire**
  - Statistiques personnelles
  - Activités récentes
  - Graphiques impact
  - Timeline d'actions
  
- ✅ **Profils volontaires**
  - Création profil
  - Modification compétences
  - Disponibilités
  - Badges et points
  
- ✅ **Multi-langue** 🌍
  - 6 langues : FR, EN, DE, ES, AR, ZH
  - Switch temps réel
  - Persistance localStorage

**Données de test** :
```typescript
// Cliquer sur "Load Sample Data" dans l'interface
// → 8 cas préremplis
// → 4 profils volontaires
// → Historique d'activités
```

---

### 🗄️ Backend API (PostgreSQL + Redis + FastAPI)

**Démarrage avec Docker Compose** :
```bash
# Démarrer tous les services
docker-compose up -d

# Services lancés :
# ✅ PostgreSQL + PostGIS (port 5432)
# ✅ Redis (port 6379)
# ✅ Backend FastAPI (port 8000)
# ✅ Celery Worker (tâches async)
# ✅ Celery Beat (tâches planifiées)
```

**Vérifier que ça marche** :
```bash
# Health check
curl http://localhost:8000/health
# → {"status": "healthy", "service": "IA2GOOD", "version": "2.0.0"}

# Documentation API
open http://localhost:8000/api/docs
# → Interface Swagger interactive
```

**API endpoints fonctionnels SANS API externe** :

#### **Cases (Cas humanitaires)** ✅
```bash
# Créer un cas
POST http://localhost:8000/api/v1/ia2good/cases
{
  "title": "Personne SDF besoin couvertures",
  "description": "...",
  "case_type": "homeless",
  "urgency": 8,
  "location": {"lat": 48.8566, "lng": 2.3522}
}

# Lister tous les cas
GET http://localhost:8000/api/v1/ia2good/cases

# Détails d'un cas
GET http://localhost:8000/api/v1/ia2good/cases/{case_id}

# Mettre à jour statut
PUT http://localhost:8000/api/v1/ia2good/cases/{case_id}
```

#### **Volunteers (Volontaires)** ✅
```bash
# Créer profil volontaire
POST http://localhost:8000/api/v1/ia2good/volunteers
{
  "name": "Jean Dupont",
  "skills": ["first_aid", "translation"],
  "availability_hours": {"monday": ["09:00-12:00"]},
  "max_distance_km": 10
}

# Liste volontaires
GET http://localhost:8000/api/v1/ia2good/volunteers

# Profil volontaire
GET http://localhost:8000/api/v1/ia2good/volunteers/{volunteer_id}
```

#### **Matching (Algorithme)** ✅
```bash
# Trouver volontaires pour un cas
POST http://localhost:8000/api/v1/ia2good/matching/find-volunteers
{
  "case_id": "uuid-du-cas",
  "max_results": 5
}

# → Retourne liste volontaires triés par score 0-100
# Score basé sur :
#   - Compétences (40 points)
#   - Distance (30 points)
#   - Disponibilité (15 points)
#   - Fiabilité (15 points)
```

#### **Assignments (Attributions)** ✅
```bash
# Assigner volontaire à cas
POST http://localhost:8000/api/v1/ia2good/assignments
{
  "case_id": "...",
  "volunteer_id": "..."
}

# Accepter/Décliner
PUT http://localhost:8000/api/v1/ia2good/assignments/{id}/accept
PUT http://localhost:8000/api/v1/ia2good/assignments/{id}/decline

# Marquer complété
PUT http://localhost:8000/api/v1/ia2good/assignments/{id}/complete
```

#### **Geolocation (Géolocalisation)** ✅
```bash
# Cas proches d'une position
GET http://localhost:8000/api/v1/ia2good/geolocation/nearby-cases?lat=48.8566&lng=2.3522&radius_km=5

# Calculer distance
POST http://localhost:8000/api/v1/ia2good/geolocation/calculate-distance
{
  "from": {"lat": 48.8566, "lng": 2.3522},
  "to": {"lat": 48.8606, "lng": 2.3376}
}

# → Utilise PostGIS (calcul précis)
```

#### **Analytics (Statistiques)** ✅
```bash
# Stats globales
GET http://localhost:8000/api/v1/ia2good/analytics/stats

# Stats volontaire
GET http://localhost:8000/api/v1/ia2good/analytics/volunteer/{volunteer_id}/stats

# Heatmap zones
GET http://localhost:8000/api/v1/ia2good/analytics/heatmap
```

---

## 🚫 Ce qui NE marche PAS sans API externe

### ❌ Fonctionnalités nécessitant APIs externes

| Fonctionnalité | API Externe Requise | Alternative Locale |
|----------------|---------------------|-------------------|
| **IA Classification cas** | OpenAI GPT-4 | ⚠️ Classification manuelle |
| **Analyse images** | Google Vision | ⚠️ Métadonnées seulement |
| **SMS notifications** | Twilio | ✅ WebSocket/Push marche |
| **Email notifications** | SendGrid | ⚠️ Logs seulement |
| **Cartes interactives** | Mapbox | ⚠️ Simple map HTML |
| **Push notifications** | Firebase | ⚠️ WebSocket marche |

---

## 📋 PROCÉDURE DE TEST COMPLÈTE

### Étape 1 : Démarrer Backend
```bash
cd /workspaces/ia2good

# Démarrer services Docker
docker-compose up -d

# Attendre 30 secondes (démarrage PostgreSQL)

# Vérifier que tout est UP
docker-compose ps
# → Tous les services doivent être "Up"

# Vérifier logs
docker-compose logs -f backend
# → Doit afficher "Application startup complete"
```

### Étape 2 : Migrations Base de données
```bash
# Exécuter migrations
docker-compose exec backend alembic upgrade head

# Ou manuellement :
docker-compose exec postgres psql -U ia2good -d ia2good -f /docker-entrypoint-initdb.d/001_initial_ia2good_schema.sql
```

### Étape 3 : Démarrer Frontend
```bash
# Terminal séparé
npm install
npm run dev

# → Frontend : http://localhost:5173
# → Backend API : http://localhost:8000/api/docs
```

### Étape 4 : Tests Manuels Interface

**Scénario de test complet** :

1. **Ouvrir** http://localhost:5173
2. **Changer langue** → Tester FR, EN, AR
3. **Cliquer "Load Sample Data"** → 8 cas chargés
4. **Onglet "Cases"** :
   - Voir liste des cas
   - Filtrer par type
   - Cliquer sur un cas → Voir détails
5. **Onglet "Report"** :
   - Remplir formulaire
   - Upload photo (optionnel)
   - Soumettre → Nouveau cas créé
6. **Onglet "Dashboard"** :
   - Voir statistiques
   - Graphiques impact
   - Timeline activités
7. **Onglet "Volunteers"** :
   - Liste volontaires
   - Cliquer profil → Voir détails
   - Modifier profil
8. **Onglet "Settings"** :
   - Configurer préférences
   - Notifications
   - Disponibilités

### Étape 5 : Tests API (Swagger)

1. **Ouvrir** http://localhost:8000/api/docs
2. **Tester endpoints** :
   - `/health` → Status OK
   - `POST /cases` → Créer cas
   - `GET /cases` → Liste cas
   - `POST /volunteers` → Créer volontaire
   - `POST /matching/find-volunteers` → Matching

---

## 🧪 Tests Automatisés

### Backend Tests
```bash
# Tests unitaires
docker-compose exec backend pytest tests/ -v

# Tests avec coverage
docker-compose exec backend pytest tests/ --cov=. --cov-report=html

# Tests spécifiques
docker-compose exec backend pytest tests/test_cases.py -v
docker-compose exec backend pytest tests/test_matching.py -v
docker-compose exec backend pytest tests/test_geo_service.py -v
```

### Frontend Tests
```bash
# Tests Vitest
npm run test

# Tests avec UI
npm run test:ui

# Coverage
npm run test:coverage
```

---

## 📊 Données de Test Disponibles

### Sample Data (Frontend)
```typescript
// 8 cas prédéfinis :
1. Personne SDF - Urgence 8/10
2. Chat blessé - Urgence 6/10
3. Famille sans logement - Urgence 9/10
4. Chien abandonné - Urgence 5/10
5. Personne âgée isolée - Urgence 7/10
6. Enfant perdu - Urgence 10/10
7. Distribution alimentaire - Urgence 4/10
8. Accident mineur - Urgence 6/10

// 4 profils volontaires :
- Marie (First Aid, Social Work) - 42 pts
- Jean (Veterinary, Transport) - 38 pts
- Sophie (Translation, Legal Aid) - 35 pts
- Ahmed (Medical, Psychology) - 51 pts
```

### Seed Data (Backend)
```bash
# Peupler base de données avec données test
docker-compose exec backend python database/seeds/seed_data.py
```

---

## 🎯 Ce qu'un utilisateur peut tester MAINTENANT

### ✅ **Expérience Utilisateur Complète**

1. **Reporter un cas** :
   - ✅ Formulaire intuitif
   - ✅ Photos upload
   - ✅ Géolocalisation automatique
   - ✅ Multi-langue
   
2. **Voir les cas** :
   - ✅ Liste/Carte
   - ✅ Filtres
   - ✅ Détails complets
   - ✅ Statut temps réel
   
3. **Devenir volontaire** :
   - ✅ Créer profil
   - ✅ Choisir compétences
   - ✅ Définir disponibilités
   - ✅ Voir matching score
   
4. **Prendre en charge** :
   - ✅ Accepter/Décliner cas
   - ✅ Marquer complété
   - ✅ Noter expérience
   - ✅ Gagner points/badges
   
5. **Dashboard personnel** :
   - ✅ Statistiques
   - ✅ Historique
   - ✅ Graphiques
   - ✅ Impact mesuré

### ✅ **Fonctionnalités Backend**

1. **CRUD complet** :
   - ✅ Cases
   - ✅ Volunteers
   - ✅ Assignments
   - ✅ Activities
   
2. **Algorithme Matching** :
   - ✅ Score 0-100
   - ✅ 4 critères pondérés
   - ✅ Optimisation équipe
   
3. **Géolocalisation** :
   - ✅ PostGIS queries
   - ✅ Distance précise
   - ✅ Recherche rayon
   - ✅ Heatmap
   
4. **Analytics** :
   - ✅ Stats temps réel
   - ✅ KPIs
   - ✅ Exports
   
5. **Tâches Async** :
   - ✅ Celery worker
   - ✅ Notifications queue
   - ✅ Analytics batch

---

## 🔧 Configuration Minimale

### .env (Backend)
```bash
DATABASE_URL=postgresql://ia2good:ia2good_password@postgres:5432/ia2good
REDIS_URL=redis://redis:6379/0
SECRET_KEY=dev-secret-key
DEBUG=true

# APIs externes → Optionnelles pour test local
OPENAI_API_KEY=  # Laisser vide
MAPBOX_TOKEN=    # Laisser vide
TWILIO_ACCOUNT_SID=  # Laisser vide
```

### .env.local (Frontend)
```bash
VITE_API_URL=http://localhost:8000/api/v1
VITE_ENABLE_DEBUG=true
```

---

## 📱 Test Mobile

### Responsive Design
```bash
# Test avec DevTools
1. Ouvrir Chrome DevTools (F12)
2. Toggle Device Toolbar (Ctrl+Shift+M)
3. Tester différents devices :
   - iPhone 12 Pro
   - Samsung Galaxy S21
   - iPad Pro
   - Pixel 5

# Ou sur réseau local
npm run dev -- --host
# → Accessible depuis téléphone : http://[votre-ip]:5173
```

---

## 🚀 Performance Tests

```bash
# Load testing
cd tests/load
python load_test.py

# Ou avec k6
k6 run k6-test.js
```

---

## ✅ CHECKLIST DE VÉRIFICATION

### Avant de tester
- [ ] Docker installé et running
- [ ] Node.js 18+ installé
- [ ] npm/pnpm installé
- [ ] Port 8000 libre (backend)
- [ ] Port 5173 libre (frontend)
- [ ] Port 5432 libre (postgres)
- [ ] Port 6379 libre (redis)

### Tests Backend
- [ ] `docker-compose up -d` → OK
- [ ] `curl http://localhost:8000/health` → healthy
- [ ] `http://localhost:8000/api/docs` → Swagger UI
- [ ] Créer un cas via API → 201 Created
- [ ] Lister cas via API → 200 OK + data

### Tests Frontend
- [ ] `npm run dev` → Démarré
- [ ] `http://localhost:5173` → Interface chargée
- [ ] Changer langue → Textes traduits
- [ ] Load Sample Data → 8 cas affichés
- [ ] Créer nouveau cas → Formulaire OK
- [ ] Voir détails cas → Modal OK
- [ ] Dashboard → Graphiques OK

### Tests Integration
- [ ] Frontend → Backend → PostgreSQL OK
- [ ] Create case frontend → Visible dans backend
- [ ] Update case backend → Visible frontend (refresh)
- [ ] Matching algorithm → Scores calculés
- [ ] Geolocation → Distances correctes

---

## 🆘 Troubleshooting

### Backend ne démarre pas
```bash
# Vérifier logs
docker-compose logs backend

# Redémarrer
docker-compose restart backend

# Rebuild
docker-compose up -d --build backend
```

### Frontend ne se connecte pas
```bash
# Vérifier CORS
# Dans microservices/ia2good/main.py
# CORS_ORIGINS doit inclure http://localhost:5173

# Vérifier API URL
# Dans .env.local : VITE_API_URL=http://localhost:8000/api/v1
```

### Base de données vide
```bash
# Exécuter migrations
docker-compose exec backend alembic upgrade head

# Ou charger schema SQL
docker-compose exec postgres psql -U ia2good -d ia2good -f /docker-entrypoint-initdb.d/001_initial_ia2good_schema.sql
```

---

## 🎉 CONCLUSION

**Ce qui fonctionne à 100% MAINTENANT** :
- ✅ Interface utilisateur complète (frontend React)
- ✅ API REST complète (backend FastAPI)
- ✅ Base de données (PostgreSQL + PostGIS)
- ✅ Cache (Redis)
- ✅ Tâches async (Celery)
- ✅ Matching algorithm
- ✅ Geolocation services
- ✅ Analytics & stats
- ✅ Multi-langue (6 langues)
- ✅ Tests unitaires & E2E

**Utilisable en production avec** :
- ⏳ Configuration APIs externes (OpenAI, Mapbox, Twilio, etc.)
- ⏳ Certificats SSL
- ⏳ Kubernetes deployment
- ⏳ Monitoring & alerting

**Prêt pour démo/test utilisateur** : ✅ OUI !

---

**Commande rapide pour tout démarrer** :
```bash
# Backend
docker-compose up -d && sleep 30

# Frontend (nouveau terminal)
npm install && npm run dev

# Ouvrir navigateur
open http://localhost:5173
```

**🎯 Test utilisateur en 2 minutes** :
1. Load Sample Data
2. Parcourir les cas
3. Créer un nouveau cas
4. Voir dashboard
5. Changer de langue

**Tout fonctionne ! 🚀**
