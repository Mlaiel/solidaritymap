# 🏥 MedCare-AI - Guide de Référence Rapide

**Version**: 1.0.0 | **Date**: 9 octobre 2025

---

## 🎯 EN BREF

**MedCare-AI** = Télémédecine IA pour zones rurales

```
Patient → Symptômes → IA Analyse → [Emergency/Urgent/Routine] → Action
                                            ↓
                                    Consultation Vidéo
                                            ↓
                                    Prescription QR
```

---

## 📊 COMPOSANTS PRINCIPAUX

| Composant | Fonction | Technologie |
|-----------|----------|-------------|
| **Symptom Analyzer** | Analyse IA symptômes | Random Forest / Neural Net |
| **Image Analyzer** | Analyse photos médicales | ResNet50 / DenseNet |
| **Doctor Matching** | Matching patient-médecin | Algorithme scoring |
| **Telemedicine** | Consultations vidéo | WebRTC / Twilio |
| **E-Prescriptions** | Ordonnances électroniques | QR codes cryptés |
| **Diagnosis Engine** | Génération diagnostics | ML + ICD-10 |

---

## 🔄 4 FLUX PRINCIPAUX

### 1️⃣ ANALYSE SYMPTÔMES

```
Input: Symptômes + Sévérité + Durée
  ↓
NLP → Vectorisation → ML Classification
  ↓
Output: Top 3 Conditions + Urgence + Recommandations
```

**Niveaux Urgence**:
- 🚨 **Emergency** (score ≥80): Appel 911/15 immédiat
- ⚠️ **Urgent** (score 60-79): Consultation <24h
- 📅 **Routine** (score 30-59): Rendez-vous normal
- 👁️ **Monitor** (score <30): Surveillance à domicile

### 2️⃣ ANALYSE IMAGES

```
Upload Photo → Validation → Preprocessing → CNN
  ↓
Peau: ResNet50 (6 classes, >85% accuracy)
X-ray: DenseNet (pneumonie/fractures/TB)
  ↓
Output: Diagnostic + Confiance + Heatmap + Recommandation
```

**Critères ABCD Mélanome**:
- A: Asymétrie
- B: Bords irréguliers
- C: Couleur variable
- D: Diamètre >6mm

### 3️⃣ TÉLÉMÉDECINE

```
Requête → Matching Médecin → Notification → WebRTC Session
  ↓
Matching basé sur:
- Spécialité (40%)
- Note médecin (30%)
- Disponibilité (20%)
- Distance (10%)
  ↓
Output: Consultation + Notes + Prescription
```

### 4️⃣ PRESCRIPTION ÉLECTRONIQUE

```
Médecin Prescription → QR Code Crypté → Patient → Pharmacie
  ↓
Validation QR:
1. Décryptage AES-256
2. Vérif signature
3. Vérif expiration
4. Vérif pas déjà distribuée
5. Vérif pharmacie autorisée
  ↓
Output: Médicaments distribués + Audit trail
```

---

## 👥 5 SCÉNARIOS TYPES

### 📍 Scénario 1: Rhume (Routine)
```
Marie, 28 ans → Symptômes mineurs → IA: 70% rhume
→ Recommandations auto-soin → Pas de consultation
Temps total: 3 minutes
```

### 🚨 Scénario 2: Douleur Thoracique (Emergency)
```
Ahmed, 55 ans → Douleur thoracique → IA: ALERTE URGENCE
→ Appel 15 automatique → Ambulance en route
Temps total: 5 minutes
```

### 🔬 Scénario 3: Grain de Beauté (Urgent)
```
Sophie, 42 ans → Photo lésion → IA: 75% mélanome
→ Consultation dermatologue → Prescription biopsie
Temps total: 26 minutes
```

### 💊 Scénario 4: Renouvellement (Routine)
```
Jean, 65 ans → Renouvellement hypertension → Consultation vidéo
→ Prescription QR → Pharmacie → Médicaments
Temps total: 33 minutes
```

### 👶 Scénario 5: Fièvre Bébé (Urgent Pédiatrique)
```
Emma, 18 mois, 39.5°C → Parents signalent → IA: URGENT
→ Pédiatre prioritaire → Diagnostic + Prescription
→ Suivi téléphonique 4h → Amélioration confirmée
Temps total: 17 minutes + suivi
```

---

## 🗄️ MODÈLES DE DONNÉES (SIMPLIFIÉ)

```
PATIENT
├─ Infos démographiques (âge, sexe, poids, taille)
├─ Allergies
├─ Conditions chroniques
├─ Médicaments actuels
└─ Contact urgence

SYMPTOM_REPORT
├─ Symptômes (JSONB flexible)
├─ Sévérité (1-10)
├─ Durée (heures)
├─ Photos
└─ Analyse IA

DIAGNOSIS
├─ Condition (nom + ICD-10)
├─ Confiance (0-1)
├─ Urgence
└─ Recommandations

CONSULTATION
├─ Type (video/chat/phone/in_person)
├─ Status (scheduled/in_progress/completed)
├─ Patient + Médecin
├─ Notes
└─ Montant

PRESCRIPTION
├─ Médicaments (nom, dosage, fréquence, durée)
├─ Instructions
├─ Date expiration
├─ QR code (crypté)
└─ Distribué (bool)

MEDICAL_IMAGE
├─ Type (skin/xray/mri/ct)
├─ URL image
└─ Analyse IA (predictions + heatmap)
```

---

## 🧠 ALGORITHMES CLÉS

### Calcul Urgence (Pseudo-code)

```python
def calculate_urgency(symptoms, patient):
    score = 0
    
    # Red flags critiques
    if "chest_pain" in symptoms: score = 90
    if "difficulty_breathing" in symptoms: score = 85
    if "severe_bleeding" in symptoms: score = 95
    
    # Sévérité subjective
    score += symptoms.severity * 5  # 1-10 → 5-50
    
    # Durée (aigu = plus urgent)
    if symptoms.duration_hours < 2: score += 20
    
    # Âge vulnérable
    if patient.age < 2: score += 25
    elif patient.age > 65: score += 15
    
    # Conditions chroniques
    if patient.chronic_conditions: score += 10
    
    # Mapping
    if score >= 80: return "emergency"
    if score >= 60: return "urgent"
    if score >= 30: return "routine"
    return "monitor"
```

### Matching Médecin (Pseudo-code)

```python
def find_best_doctor(requirements):
    candidates = filter_doctors(
        specialty=requirements.specialty,
        available=True,
        language=requirements.language
    )
    
    for doctor in candidates:
        score = 0
        score += doctor.rating * 40          # 0-5★ → 0-200
        score += (30 - doctor.avg_response)  # Temps réponse
        score += symptom_match(doctor) * 20  # Expertise
        if in_person:
            score += distance_score(doctor)  # Proximité
        
        doctor.match_score = score
    
    return max(candidates, key=lambda d: d.match_score)
```

---

## 🔒 SÉCURITÉ & CONFORMITÉ

### HIPAA (US Healthcare Privacy)

✅ **Cryptage**: AES-256 repos + TLS 1.3 transit  
✅ **Audit**: Log TOUS accès données médicales  
✅ **Rétention**: 7 ans minimum  
✅ **Accès**: RBAC strict (patient/doctor/pharmacist)  
✅ **Backup**: Encrypted backups quotidiens  

### GDPR (EU Data Protection)

✅ **Consentement**: Explicite pour chaque usage  
✅ **Accès**: Export complet données (JSON/PDF)  
✅ **Oubli**: Anonymisation (pas suppression - légalement requis)  
✅ **Portabilité**: Export machine-readable  
✅ **Notification**: Breach notification <72h  

### Rôles & Permissions

| Rôle | Permissions |
|------|-------------|
| **Patient** | Créer symptômes, voir ses données, télécharger ordonnances |
| **Doctor** | Voir patients assignés, créer diagnostics, prescrire |
| **Pharmacist** | Vérifier ordonnances, marquer distribué |
| **Admin** | Tout (avec audit) |

---

## 🔗 INTÉGRATIONS

### Avec IA2Good

```python
# Auth unifiée (JWT)
user = authenticate_ia2good_jwt(token)

# Notifications
notify_patient(diagnosis, urgency="high")

# Media service
upload_medical_image(file, private=True, lossless=True)
```

### Services Externes

| Service | Usage | Config |
|---------|-------|--------|
| **Twilio Video** | WebRTC consultations | TWILIO_ACCOUNT_SID, API_KEY |
| **Stripe** | Paiements consultations | STRIPE_SECRET_KEY |
| **SendGrid** | Emails prescriptions | SENDGRID_API_KEY |
| **AWS S3** | Stockage images | S3_BUCKET, ACCESS_KEY |

---

## 📈 MÉTRIQUES KPI

### Business
- 📊 **Symptom Reports**: Nombre analyses/jour
- 🏥 **Consultations**: Nombre consultations/jour
- 💊 **Prescriptions**: Ordonnances émises/jour
- ⭐ **Satisfaction**: Score patient (1-5)

### Quality
- 🎯 **IA Accuracy**: IA vs diagnostic final médecin
- ⏱️ **Response Time**: Médecin répond <5min
- 📹 **Video Quality**: Score qualité WebRTC >4/5
- 🔒 **Security**: Audit logs 100% complets

### Technical
- 🚀 **API Latency**: p95 <200ms
- 🧠 **ML Inference**: <2s par prédiction
- 💾 **DB Queries**: p95 <50ms
- ⚡ **Uptime**: >99.9%

---

## ✅ CHECKLIST IMPLÉMENTATION

### Phase 1: Foundation ✅
- [x] Schéma DB PostgreSQL
- [x] Modèles Pydantic
- [x] Routes API structure
- [ ] Connexion DB réelle
- [ ] JWT auth intégré
- [ ] Audit logging

### Phase 2: Core Features 🔄
- [ ] Analyse symptômes ML
- [ ] Calcul urgence
- [ ] Matching médecins
- [ ] CRUD patients complet
- [ ] CRUD consultations
- [ ] Prescriptions électroniques

### Phase 3: AI/ML 📋
- [ ] Training symptom classifier
- [ ] Training skin model (ResNet50)
- [ ] Training X-ray model (DenseNet)
- [ ] Model serving
- [ ] Model monitoring

### Phase 4: WebRTC 📋
- [ ] Twilio integration
- [ ] Video rooms
- [ ] Recording (avec consentement)
- [ ] Quality monitoring

### Phase 5: Security 📋
- [ ] HIPAA compliance
- [ ] GDPR compliance
- [ ] Penetration testing
- [ ] Security audit

### Phase 6: Integration 📋
- [ ] IA2Good auth
- [ ] Notifications
- [ ] Media service
- [ ] Payment processing

---

## 🚀 QUICK START

### Installation

```bash
cd /workspaces/ia2good/microservices/medcare-ai

# Install dependencies
pip install -r requirements.txt

# Setup database
psql -U postgres -d ia2good -f schema.sql

# Configure
cp .env.example .env
# Edit .env with your values

# Run
uvicorn main:app --reload --port 8004
```

### Test API

```bash
# Health check
curl http://localhost:8004/health

# Report symptoms (requires auth)
curl -X POST http://localhost:8004/medcare/symptoms/report \
  -H "Authorization: Bearer YOUR_JWT" \
  -H "Content-Type: application/json" \
  -d '{
    "patient_id": "...",
    "symptoms": {"pain": {"location": "abdomen", "severity": 7}},
    "severity": 7,
    "duration_hours": 12,
    "body_parts": ["abdomen"]
  }'
```

---

## 📚 RESSOURCES

### Documentation Complète
- 📖 [MEDCARE_LOGIC_SCENARIOS.md](./MEDCARE_LOGIC_SCENARIOS.md) - Détails complets
- 📝 [README.md](../../microservices/medcare-ai/README.md) - Guide technique
- 🔒 [SECURITY.md](../../SECURITY.md) - Politique sécurité

### Standards Médicaux
- **ICD-10**: https://www.who.int/classifications/icd
- **HIPAA**: https://www.hhs.gov/hipaa
- **GDPR**: https://gdpr.eu

### Tech Stack
- **FastAPI**: https://fastapi.tiangolo.com
- **PostgreSQL**: https://www.postgresql.org
- **scikit-learn**: https://scikit-learn.org
- **TensorFlow**: https://www.tensorflow.org
- **Twilio Video**: https://www.twilio.com/video

---

## 🆘 SUPPORT

**Équipe Développement IA2Good**
- 📧 Email: dev@ia2good.com
- 💬 Slack: #medcare-dev
- 🐛 Issues: GitHub Issues
- 📞 Urgences: +33 1 23 45 67 89

---

**Dernière mise à jour**: 9 octobre 2025  
**Maintenu par**: @Mlaiel & Équipe Dev  
**License**: MIT

