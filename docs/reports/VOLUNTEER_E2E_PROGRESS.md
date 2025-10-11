# TESTS END-TO-END MODULE VOLUNTEER - PROGRESSION

**Date**: 10 octobre 2025  
**Statut**: 🚧 EN COURS

---

## ✅ Problèmes résolus

### 1. Authentication JWT
- **Problème**: Backend IA2GOOD utilisait un secret key différent
- **Solution**: Créé `scripts/generate_ia2good_token.py` avec le bon secret
- **Secret key**: `CHANGE_THIS_IN_PRODUCTION_ia2good_secret_key_2024`
- **Format token**: Doit contenir `user_id` et `roles` (plural)

### 2. Base de données PostgreSQL
- **Problème**: Backend ne se connectait pas à PostgreSQL
- **Solution**: Démarré PostgreSQL via `docker-compose up -d postgres`
- **URL**: `postgresql://ia2good:ia2good@localhost:5432/ia2good`
- **Tables**: Existantes (ia2good_volunteer_profiles, ia2good_cases, etc.)

### 3. Code d'authentification
- **Problème**: Code cherchait `current_user["id"]` mais token contient `user_id`
- **Solution**: 
  - Créé fonction helper `get_user_id(current_user)` 
  - Gère les deux formats (`user_id` et `id`)
  - Modifié ligne 106 et ligne 132 du fichier volunteers.py

### 4. Schéma Pydantic
- **Problème**: `VolunteerProfileCreate` ne contient pas `full_name`, `phone`, `email`
- **Solution**: 
  - Récupérer `name` et `email` depuis le JWT token
  - Laisser `phone` à None (sera rempli plus tard)
  - Mapper correctement `availability_schedule` → `availability_hours`

---

## 🚀 Scripts créés

### 1. `/workspaces/ia2good/scripts/generate_ia2good_token.py`
Génère des JWT tokens valides pour IA2GOOD avec :
- Roles: volunteer, user, admin, moderator
- Secret key correct
- Format compatible avec `api/dependencies.py`

**Usage**:
```bash
python scripts/generate_ia2good_token.py volunteer
python scripts/generate_ia2good_token.py user
```

### 2. `/workspaces/ia2good/test_volunteer_e2e.sh`
Tests end-to-end complets du module Volunteer :
- 40+ tests couvrant tous les endpoints
- Sections: Auth, Profiles, Discovery, Cases, Matching, Assignments, Analytics, Geo, Civic, Chat
- Format: Bash avec compteurs PASSED/FAILED/SKIPPED

### 3. `/workspaces/ia2good/test_quick_volunteer.sh`
Tests rapides pour debugging :
- Création de profil volunteer
- Liste des volunteers

---

## 📊 État actuel des tests

### Backend accessible
- ✅ Health check: `http://localhost:8001/health`
- ✅ OpenAPI docs: `http://localhost:8001/api/docs`
- ✅ API prefix: `/api/v1/ia2good`

### Authentication
- ✅ Token généré avec bon format
- ✅ Endpoint debug: `/volunteers/debug/me` → 200 OK
- ✅ JWT vérifié et validé

### Volunteers endpoints
- ✅ GET `/volunteers?limit=5` → 200 OK (retourne 1 volunteer existant)
- 🚧 POST `/volunteers` → En cours de correction
  - Problème actuel: Mapping des champs du schéma
  - Fix appliqué: Utilisation du token JWT pour full_name et email

---

## 🔍 Prochaines étapes

1. **Tester POST /volunteers** avec les corrections appliquées
2. **Vérifier tous les endpoints** listés dans test_volunteer_e2e.sh
3. **Corriger les occurrences** restantes de `current_user["id"]` dans le fichier
4. **Exécuter le test complet** end-to-end
5. **Atteindre 100%** de réussite

---

## 📝 Commandes utiles

### Démarrer PostgreSQL
```bash
cd /workspaces/ia2good
docker-compose up -d postgres
```

### Démarrer le backend IA2GOOD
```bash
cd /workspaces/ia2good/microservices/ia2good
python -m uvicorn main:app --host 0.0.0.0 --port 8001 --reload
```

### Générer un token
```bash
python /workspaces/ia2good/scripts/generate_ia2good_token.py volunteer
```

### Tester rapidement
```bash
bash /workspaces/ia2good/test_quick_volunteer.sh
```

### Tests complets
```bash
bash /workspaces/ia2good/test_volunteer_e2e.sh
```

---

## 🐛 Bugs connus à corriger

1. **volunteers.py ligne 301, 356, 486, 535, 580**: Remplacer `current_user["id"]` par `get_user_id(current_user)`
2. **Vérifier schema mapping**: S'assurer que tous les champs Pydantic correspondent aux champs du modèle SQLAlchemy
3. **Tester avec données réelles**: Créer plusieurs volunteers et cases pour tester le matching

---

## 🎯 Objectif final

**Module Volunteer 100% fonctionnel end-to-end** avec :
- ✅ Création de profils volunteers
- ✅ Recherche et découverte de volunteers
- ✅ Création de cases
- ✅ Matching intelligent volunteer-case
- ✅ Workflow d'assignments complet
- ✅ Analytics et statistiques
- ✅ Géolocalisation
- ✅ Communication temps réel

**Critère de succès**: `bash test_volunteer_e2e.sh` → 100% (40/40 tests passés)
