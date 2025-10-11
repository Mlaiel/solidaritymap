# Guide de Test End-to-End - IA2Good

## Architecture Professionnelle

Tous les services sont orchestrés par **Docker Compose** - aucun script manuel nécessaire.

```
┌─────────────────────────────────────────────────────────────┐
│                    DOCKER COMPOSE                            │
├─────────────────────────────────────────────────────────────┤
│  Infrastructure                                              │
│  ├── PostgreSQL (5432) - Base de données commune            │
│  ├── Redis (6379) - Cache & sessions                        │
│  └── MinIO (9000/9001) - Stockage S3                        │
│                                                              │
│  Backend Services                                            │
│  ├── IA2Good API (8001) - Gestion volontaires              │
│  ├── EduVerify API (8002) - Vérification éducation         │
│  └── MedCare API (8003) - Assistance médicale              │
└─────────────────────────────────────────────────────────────┘
```

## Démarrage Professionnel

### 1. Démarrer TOUS les services

```bash
cd /workspaces/ia2good
docker-compose up -d
```

Cette commande unique démarre :
- ✅ PostgreSQL avec PostGIS
- ✅ Redis
- ✅ MinIO (S3)
- ✅ IA2Good API (port 8001)
- ✅ EduVerify API (port 8002)
- ✅ MedCare API (port 8003)

### 2. Vérifier l'état des services

```bash
docker-compose ps
```

### 3. Voir les logs

```bash
# Tous les services
docker-compose logs -f

# Un service spécifique
docker-compose logs -f ia2good-api
docker-compose logs -f eduverify-api
docker-compose logs -f medcare-api
```

### 4. Arrêter tous les services

```bash
docker-compose down
```

### 5. Rebuild après modifications

```bash
docker-compose up -d --build
```

## Tests End-to-End

Une fois tous les services démarrés, lancez les tests :

```bash
./scripts/tests/test_e2e_complete.sh
```

Ce script teste automatiquement :

### Module 1: IA2GOOD
1. ✅ Création profil volontaire
2. ✅ Mise à jour profil
3. ✅ Signalement de cas
4. ✅ Liste des cas
5. ✅ Statistiques volontaire

### Module 2: EDUVERIFY
1. ✅ Upload de contenu éducatif (S3/MinIO)
2. ✅ Liste des contenus
3. ✅ Fact-checking RÉEL (DuckDuckGo + Wikipedia + OpenAI)
4. ✅ Génération de quiz AI (OpenAI)
5. ✅ Analytics dashboard
6. ✅ Statistiques par matière
7. ✅ Chatrooms WebSocket

### Module 3: MEDCARE
1. ✅ Création profil patient
2. ✅ Création consultation
3. ✅ Vérificateur de symptômes AI
4. ✅ Dossier médical
5. ✅ Prise de rendez-vous
6. ✅ Triage d'urgence

### Vérification Base de Données
- ✅ Toutes les données persistées en PostgreSQL
- ✅ Pas de mocks ni simulations
- ✅ Intégration réelle avec APIs externes

## Health Checks

Vérifiez la santé de chaque service :

```bash
# Infrastructure
curl http://localhost:5432  # PostgreSQL
curl http://localhost:6379  # Redis
curl http://localhost:9000  # MinIO

# APIs
curl http://localhost:8001/health  # IA2Good
curl http://localhost:8002/health  # EduVerify
curl http://localhost:8003/health  # MedCare
```

## Configuration

Toutes les variables d'environnement sont dans `.env` :

```env
# Database
DATABASE_URL=postgresql://ia2good:ia2good_password@localhost:5432/ia2good

# Redis
REDIS_URL=redis://localhost:6379/0

# MinIO/S3
S3_ENDPOINT_URL=http://localhost:9000
S3_ACCESS_KEY=minioadmin
S3_SECRET_KEY=minioadmin123

# OpenAI (optionnel pour quiz & fact-checking amélioré)
OPENAI_API_KEY=sk-...

# Ports
IA2GOOD_PORT=8001
EDUVERIFY_PORT=8002
MEDCARE_PORT=8003
```

## Accès aux Services

### APIs Backend
- **IA2Good**: http://localhost:8001/docs
- **EduVerify**: http://localhost:8002/docs
- **MedCare**: http://localhost:8003/docs

### Infrastructure
- **MinIO Console**: http://localhost:9001 (minioadmin / minioadmin123)
- **PostgreSQL**: localhost:5432 (ia2good / ia2good_password)
- **Redis**: localhost:6379

### Frontend
```bash
npm run dev
# Puis accéder à http://localhost:5173
```

## Troubleshooting

### Service ne démarre pas
```bash
# Voir les logs
docker-compose logs <service-name>

# Restart un service spécifique
docker-compose restart <service-name>
```

### Rebuild complet
```bash
# Supprimer tout et reconstruire
docker-compose down -v
docker-compose up -d --build
```

### Vérifier la base de données
```bash
docker exec -it ia2good-postgres psql -U ia2good -d ia2good

# Commandes SQL utiles
\dt                           # Liste des tables
SELECT COUNT(*) FROM volunteers;
SELECT COUNT(*) FROM eduverify_content;
SELECT COUNT(*) FROM medcare_patients;
```

## Résultats Attendus

Après les tests E2E, vous devriez avoir :

✅ **Taux de réussite: 100%**
✅ **Tous les modules fonctionnels**
✅ **Données persistées en PostgreSQL**
✅ **Aucun mock ni simulation**
✅ **Prêt pour intégration IACherie**

## Architecture Fichiers

```
/workspaces/ia2good/
├── docker-compose.yml          # Orchestration de TOUT
├── .env                        # Configuration centralisée
├── microservices/
│   ├── ia2good/
│   │   ├── Dockerfile
│   │   ├── main.py
│   │   └── requirements.txt
│   ├── eduverify/
│   │   ├── Dockerfile
│   │   ├── main.py
│   │   └── requirements.txt
│   └── medcare-ai/
│       ├── Dockerfile
│       ├── main.py
│       └── requirements.txt
└── scripts/
    └── tests/
        └── test_e2e_complete.sh  # Tests automatisés
```

## Prochaines Étapes

Une fois les tests E2E validés à 100% :

1. ✅ Nettoyage du code terminé (guardian supprimé)
2. ✅ Architecture Docker Compose professionnelle
3. ✅ Tous les mocks supprimés (implémentations réelles)
4. ⏳ **Validation E2E en cours**
5. 🎯 **Prêt pour intégration IACherie**

---

**Note**: Cette architecture est production-ready. Aucun script de démarrage manuel n'est nécessaire - tout est géré par Docker Compose de manière professionnelle.
