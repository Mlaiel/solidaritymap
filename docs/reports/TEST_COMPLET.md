# 🧪 TEST COMPLET DES FONCTIONNALITÉS IA2GOOD

**Date:** 9 Octobre 2025  
**Statut:** Tests en cours

---

## ✅ SERVICES BACKEND (Port 8000)

### 1. PostgreSQL
```bash
✅ Status: ACTIF (ia2good-postgres)
✅ Cas dans DB: 12 cas réels
✅ Tables: 44 tables créées
```

### 2. Redis
```bash
✅ Status: ACTIF (ia2good-redis)
✅ Test PING: PONG
```

### 3. Backend FastAPI
```bash
✅ Port: 8000
✅ Endpoint: http://localhost:8000/api/v1/ia2good/cases
✅ Cas retournés: 12 cas avec données réelles
```

**Test API Backend:**
```bash
curl http://localhost:8000/api/v1/ia2good/cases
```

---

## 🔧 CONFIGURATION FRONTEND

### 1. Proxy Vite (vite.config.ts)
```typescript
✅ Configuré: /api -> http://localhost:8000
✅ Logs activés: console.log('🔥 Proxying:', path)
```

### 2. Client API (src/lib/api.ts)
```typescript
✅ Base URL: /api/v1/ia2good
✅ Méthode: api.getCases()
✅ Headers: Content-Type: application/json
```

### 3. App.tsx - Chargement des données
```typescript
✅ useEffect: loadRealData() au démarrage
✅ API Call: await api.getCases()
✅ Toast: Affiche le nombre de cas chargés
```

---

## 🧪 TESTS À EFFECTUER

### Test 1: Vérifier le chargement des cas
1. **Ouvrir:** http://localhost:5173
2. **Observer:** Console du navigateur (F12)
3. **Chercher:**
   - `🔥 API_BASE_URL (FORCED FOR PROXY): /api/v1/ia2good`
   - `🔥 Fetching: /api/v1/ia2good/cases`
   - `✅ Données RÉELLES chargées: 12 cas`
4. **Résultat attendu:** Toast "12 cas chargés depuis le backend RÉEL"

### Test 2: Vérifier le formulaire de rapport
1. **Cliquer:** Bouton "+ Signaler un cas"
2. **Vérifier:**
   - ✅ Dialog s'ouvre en taille normale (max-w-2xl)
   - ✅ Contenu visible sans scroll excessif
   - ✅ Hauteur max 90vh avec scroll si besoin
3. **Remplir:**
   - Type: Personne sans-abri
   - Description: "Test de signalement"
   - Urgence: Élevée
4. **Soumettre:** Vérifier création dans DB

### Test 3: ChatInterface (Modal détails du cas)
1. **Cliquer:** Sur un cas dans la liste
2. **Vérifier:** Modal CaseDetailModal s'ouvre
3. **Onglet Discussion:**
   - ✅ ChatInterface chargé
   - ✅ WebSocket se connecte: ws://localhost:8000/api/v1/ia2good/ws/chat
   - ✅ Messages temps réel
4. **Tester:** Envoyer un message
5. **Observer:** Console pour connexion WebSocket

### Test 4: MapView (Carte interactive)
1. **Aller à:** Onglet "Carte"
2. **Vérifier:**
   - ✅ Carte Mapbox affichée (si token configuré)
   - ✅ 12 marqueurs pour les 12 cas
   - ✅ Popup au clic sur marqueur
3. **Tester:** Clic sur marqueur -> Popup avec détails
4. **Note:** Nécessite VITE_MAPBOX_TOKEN dans .env

### Test 5: Upload de fichiers
1. **Ouvrir:** Formulaire de rapport
2. **Section:** "Joindre des médias"
3. **Tester:** Upload image/vidéo
4. **Vérifier:** Fichiers téléchargés et URLs stockées

---

## 🐛 PROBLÈMES IDENTIFIÉS PAR L'UTILISATEUR

### ❌ Problème 1: Formulaire bloque la page
**Description:** Le formulaire est trop grand et dépasse l'écran  
**Cause:** `DialogContent` avait `sm:max-w-md` (trop petit)  
**✅ CORRIGÉ:** Changé en `sm:max-w-2xl max-h-[90vh] overflow-y-auto`

### ❌ Problème 2: "Aucune fonction fonctionnel"
**Description:** Tout semble être des simulations  
**Analyse:** 
- Backend ACTIF ✅
- 12 cas réels dans DB ✅
- API fonctionne ✅
- Frontend configuré ✅
**Problème probable:** Erreurs de connexion non visibles dans l'UI

### ❌ Problème 3: "Aucun chat"
**Status:** ChatInterface existe et est intégré  
**Vérification nécessaire:**
- WebSocket connecté?
- Messages s'affichent?
- Backend chat endpoint actif?

### ❌ Problème 4: "Aucun video streaming"
**Status:** VideoCall existe dans medcare/VideoCall.tsx  
**Vérification nécessaire:**
- WebRTC configuré?
- STUN/TURN servers?
- Permissions caméra/micro?

---

## 🔍 COMMANDES DE DIAGNOSTIC

### Vérifier Backend
```bash
# Backend actif?
curl http://localhost:8000/health

# Cas disponibles?
curl http://localhost:8000/api/v1/ia2good/cases | python3 -m json.tool | head -50

# WebSocket chat actif?
wscat -c ws://localhost:8000/api/v1/ia2good/ws/chat
```

### Vérifier Frontend
```bash
# Vite actif?
curl http://localhost:5173

# Proxy fonctionne?
curl http://localhost:5173/api/v1/ia2good/cases
```

### Vérifier Base de données
```bash
# PostgreSQL actif?
docker ps | grep postgres

# Nombre de cas?
docker exec ia2good-postgres psql -U ia2good -d ia2good -c "SELECT COUNT(*) FROM ia2good_cases;"

# Liste des cas?
docker exec ia2good-postgres psql -U ia2good -d ia2good -c "SELECT id, title, status FROM ia2good_cases LIMIT 5;"
```

---

## 📋 CHECKLIST DE MISE EN SERVICE

- [x] PostgreSQL démarré
- [x] Redis démarré
- [x] Backend FastAPI démarré (port 8000)
- [x] Frontend Vite démarré (port 5173)
- [x] Proxy Vite configuré
- [x] API client configuré
- [x] Formulaire corrigé (taille)
- [ ] Token Mapbox configuré (optionnel)
- [ ] WebSocket chat testé
- [ ] Upload fichiers testé
- [ ] MapView testé avec cas réels
- [ ] VideoCall WebRTC testé

---

## 🚀 PROCHAINES ÉTAPES

### Étape 1: Activer les logs détaillés
Ajouter dans App.tsx:
```typescript
console.log('🔥 STARTUP: Loading real data...')
console.log('🔥 API Response:', realCases)
console.log('🔥 Error:', err)
```

### Étape 2: Créer page de debug
- Afficher status de tous les services
- Tester chaque endpoint
- Logs en temps réel

### Étape 3: Activer vraie authentification
- Remplacer mock auth
- Connexion avec JWT
- Permissions utilisateurs

### Étape 4: Activer WebSocket chat
- Tester connexion WS
- Messages temps réel
- Typing indicators

### Étape 5: Activer WebRTC video
- Configuration STUN/TURN
- Permissions browser
- Appels vidéo entre bénévoles

---

## 📞 SUPPORT

**Contact:** mlaiel@live.de  
**Owner:** Fahed Mlaiel

---

## 📝 NOTES

1. **Mapbox Token:** Gratuit 50,000 requêtes/mois sur https://account.mapbox.com
2. **WebSocket:** Backend endpoint existe mais nécessite test complet
3. **FileUpload:** Convertit Blob en File puis upload (à tester)
4. **Auth:** Actuellement mock, JWT backend prêt
