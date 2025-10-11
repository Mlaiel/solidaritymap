# 🎯 Plan d'Action - Résolution des 81 TODOs

## 📊 Vue d'Ensemble
- **Total TODOs:** 81
- **Nouveaux modules (DB/Auth):** 18 TODOs
- **Modules originaux:** 63 TODOs
- **Fichiers concernés:** 15

---

## 🔴 PHASE 1: Infrastructure (PRIORITÉ MAXIMALE)
*Débloquer tous les modules*

### 1.1 Database Layer
**Fichier:** `utils/database.py` (à créer)
- [ ] Configuration PostgreSQL/SQLAlchemy
- [ ] Session manager async
- [ ] Connection pooling
- [ ] Migration setup (Alembic)

**Impact:** Débloque 30+ TODOs dans les routes

### 1.2 Authentication
**Fichier:** `utils/auth.py` (à créer)
- [ ] JWT token verification
- [ ] get_current_user() réel
- [ ] Role-based access (patient/doctor/admin)
- [ ] Permission decorators

**Impact:** Débloque 20+ TODOs dans les routes

---

## 🟠 PHASE 2: Services Core (PRIORITÉ HAUTE)
*Compléter la logique métier principale*

### 2.1 Symptom Analyzer (4 TODOs)
**Fichier:** `services/symptom_analyzer.py`
- [ ] Load ML model (Random Forest/Neural Network)
- [ ] NLP symptom parsing
- [ ] TF-IDF vectorization
- [ ] Urgency calculation algorithm

**Lignes:** 45, 68, 89, 112

### 2.2 Diagnosis Engine (5 TODOs)
**Fichier:** `services/diagnosis_engine.py`
- [ ] Load medical knowledge base (ICD-10)
- [ ] Differential diagnosis algorithm
- [ ] Contraindication checking
- [ ] Confidence scoring

**Lignes:** 38, 62, 95, 118, 142

### 2.3 Doctor Matching (4 TODOs)
**Fichier:** `services/doctor_matching.py`
- [ ] Availability checking (DB query)
- [ ] Scoring algorithm (specialty, rating, distance)
- [ ] Wait time calculation
- [ ] Doctor notification

**Lignes:** 56, 78, 102, 125

---

## 🟡 PHASE 3: ML & Image Analysis (PRIORITÉ MOYENNE)

### 3.1 Image Analyzer (4 TODOs)
**Fichier:** `services/image_analyzer.py`
- [ ] Load ResNet50 (skin conditions)
- [ ] Load DenseNet (X-rays)
- [ ] Image preprocessing pipeline
- [ ] Grad-CAM visualization

**Lignes:** 45, 89, 134, 178

### 3.2 Model Training Scripts (10 TODOs)
**Fichiers:** `ml_models/*.py`
- [ ] train_skin_model.py (4 TODOs)
- [ ] train_symptom_classifier.py (2 TODOs)
- [ ] train_xray_model.py (4 TODOs)

**Note:** Non-bloquants, peuvent être faits plus tard

---

## 🟢 PHASE 4: Features Avancées (PRIORITÉ BASSE)

### 4.1 WebRTC Service (4 TODOs)
**Fichier:** `services/webrtc_service.py`
- [ ] Twilio integration
- [ ] Room management
- [ ] Token generation
- [ ] Recording

**Lignes:** 34, 56, 78, 102

### 4.2 Prescriptions (10 TODOs)
**Fichier:** `api/routes/prescriptions.py`
- [ ] QR code generation
- [ ] Verification logic
- [ ] Pharmacy integration
- [ ] Dispensing tracking

### 4.3 Consultations (8 TODOs)
**Fichier:** `api/routes/consultations.py`
- [ ] WebRTC integration
- [ ] Payment processing
- [ ] Recording management
- [ ] Summary generation

---

## 📋 Ordre d'Exécution Recommandé

### Sprint 1: Infrastructure (2-3 jours)
1. ✅ Créer `utils/database.py`
2. ✅ Créer `utils/auth.py`
3. ✅ Tester connexion DB
4. ✅ Remplacer tous les placeholders

### Sprint 2: Services Core (3-4 jours)
5. ✅ Compléter Symptom Analyzer
6. ✅ Compléter Diagnosis Engine
7. ✅ Compléter Doctor Matching
8. ✅ Tests d'intégration

### Sprint 3: ML & Images (4-5 jours)
9. ✅ Implémenter Image Analyzer
10. ✅ Intégrer modèles ML
11. ✅ Tests de prédiction

### Sprint 4: Features Avancées (3-4 jours)
12. ✅ WebRTC integration
13. ✅ Prescriptions complètes
14. ✅ Consultations complètes

### Sprint 5: Finalisation (2 jours)
15. ✅ Tests end-to-end
16. ✅ Documentation
17. ✅ Code review
18. ✅ Déploiement

---

## 🚀 Commencer Par Quoi?

**RECOMMANDATION: Phase 1 - Infrastructure**

Raison: Débloque 50+ TODOs d'un coup!

Voulez-vous que je commence par:
1. **Database Layer** (utils/database.py) ?
2. **Authentication** (utils/auth.py) ?
3. Ou un **service spécifique** ?

