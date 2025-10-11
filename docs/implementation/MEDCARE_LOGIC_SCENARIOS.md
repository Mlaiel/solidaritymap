# 🏥 MedCare-AI - Logiques et Scénarios d'Utilisation

**Date**: 9 octobre 2025  
**Version**: 1.0.0  
**Status**: Document de Référence

---

## 📋 TABLE DES MATIÈRES

1. [Vue d'Ensemble](#vue-densemble)
2. [Architecture des Flux](#architecture-des-flux)
3. [Scénarios d'Utilisation Détaillés](#scénarios-dutilisation-détaillés)
4. [Logiques Métier](#logiques-métier)
5. [Modèles de Données](#modèles-de-données)
6. [Sécurité et Conformité](#sécurité-et-conformité)
7. [Intégrations](#intégrations)

---

## 🎯 VUE D'ENSEMBLE

### Mission
MedCare-AI est un service de télémédecine et diagnostic IA pour zones rurales et sous-desservies.

### Composants Principaux

```
┌─────────────────────────────────────────────────────────────┐
│                      MEDCARE-AI                              │
│                                                              │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐     │
│  │   Symptom    │  │   Medical    │  │ Telemedicine │     │
│  │   Analysis   │  │    Image     │  │   (WebRTC)   │     │
│  │     (ML)     │  │   Analysis   │  │              │     │
│  └──────────────┘  └──────────────┘  └──────────────┘     │
│                                                              │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐     │
│  │   Doctor     │  │ Electronic   │  │  Diagnosis   │     │
│  │   Matching   │  │Prescriptions │  │    Engine    │     │
│  └──────────────┘  └──────────────┘  └──────────────┘     │
└─────────────────────────────────────────────────────────────┘
```

### Technologies Clés
- **FastAPI**: API REST
- **PostgreSQL**: Base de données médicales (HIPAA-compliant)
- **ML/IA**: scikit-learn, TensorFlow, PyTorch
- **WebRTC**: Vidéo consultations en temps réel
- **JWT**: Authentification sécurisée

---

## �� ARCHITECTURE DES FLUX

### Flux 1: Analyse de Symptômes

```
Patient → Symptômes → IA Analyse → Diagnostic Préliminaire → Recommandations
                          ↓
                    Niveau d'Urgence
                          ↓
                    ┌─────┴─────┐
                    │           │
            Emergency      Routine/Urgent
                    │           │
                    ↓           ↓
            911/Urgences  Consultation Médecin
```

**Étapes détaillées:**

1. **Saisie Patient**
   - Symptômes (texte libre + structuré)
   - Sévérité (1-10)
   - Durée (heures)
   - Parties du corps affectées
   - Photos optionnelles

2. **Analyse IA**
   - NLP: Extraction des entités médicales
   - Vectorisation: TF-IDF des symptômes
   - Classification ML: Random Forest ou Neural Network
   - Génération: Top 3 conditions probables

3. **Calcul d'Urgence**
   ```python
   Facteurs:
   - Symptômes spécifiques (douleur thoracique → urgence)
   - Sévérité (≥8/10 → urgent)
   - Durée (>72h → plus urgent)
   - Âge (enfants/aînés → priorité)
   - Conditions chroniques (facteur aggravant)
   ```

4. **Sortie**
   - Liste conditions probables + confiance
   - Niveau urgence: emergency/urgent/routine/monitor
   - Recommandations spécifiques
   - Questions de suivi
   - Disclaimer médical

### Flux 2: Analyse d'Images Médicales

```
Patient → Upload Image → Prétraitement → Modèle CNN → Diagnostic IA → Rapport
                                             ↓
                                      ┌──────┴──────┐
                                      │             │
                            Conditions Peau    Radiographie
                            (ResNet50)      (DenseNet)
```

**Types d'images supportés:**

1. **Conditions Cutanées** (ResNet50 fine-tuned)
   - Classes: eczéma, psoriasis, acné, mélanome, éruption, brûlure
   - Précision cible: >85%
   - Sensibilité mélanome: >90% (critique)
   - Input: 224x224 RGB

2. **Radiographies** (DenseNet)
   - Détection: pneumonie, fractures, tuberculose
   - Dataset: ChestX-ray14
   - Précision cible: >85%
   - Input: 256x256 grayscale

**Pipeline traitement:**
```python
1. Validation format (JPEG/PNG)
2. Redimensionnement standardisé
3. Normalisation pixels
4. Augmentation données (si nécessaire)
5. Inférence modèle
6. Post-traitement (seuil confiance)
7. Génération rapport avec heatmap (Grad-CAM)
```

### Flux 3: Télémédecine (Consultation Vidéo)

```
Patient Request → Doctor Matching → Notification → Rendez-vous → WebRTC Session → Notes & Prescription
                       ↓
                 Algorithme Matching:
                 - Spécialité requise
                 - Disponibilité immédiate
                 - Langue commune
                 - Note médecin (>4.5★)
                 - Distance (si présentiel)
```

**Étapes consultation:**

1. **Requête Consultation**
   ```json
   {
     "symptom_report_id": "uuid",
     "urgency": "urgent",
     "preferred_specialty": "dermatology",
     "preferred_time": "2025-10-09T14:00:00Z",
     "consultation_type": "video"
   }
   ```

2. **Matching Médecin**
   - Filtrage par spécialité
   - Vérification disponibilité
   - Scoring:
     * Note patient (40%)
     * Temps réponse moyen (30%)
     * Expertise symptômes (20%)
     * Distance (10% si présentiel)

3. **Setup WebRTC**
   ```javascript
   // Signaling via WebSocket
   // STUN/TURN servers pour NAT traversal
   // Peer-to-peer encrypted connection
   // Recording avec consentement
   ```

4. **Session Vidéo**
   - Chat temps réel
   - Partage écran (images médicales)
   - Enregistrement (optionnel, avec consentement)
   - Notes médecin en temps réel

5. **Post-Consultation**
   - Résumé diagnostic
   - Notes médecin
   - Prescription électronique
   - Rendez-vous suivi (si nécessaire)
   - Facture

### Flux 4: Prescription Électronique

```
Médecin Prescription → Génération QR Code → Envoi Patient → Validation Pharmacie → Distribution
                             ↓
                      Données cryptées:
                      - Patient ID
                      - Médicaments + dosages
                      - Date émission
                      - Date expiration
                      - Signature numérique
```

**Structure prescription:**
```json
{
  "medications": [
    {
      "name": "Amoxicillin",
      "dosage": "500mg",
      "frequency": "3 times daily",
      "duration_days": 7,
      "instructions": "Take with food"
    }
  ],
  "instructions": "Complete full course even if symptoms improve",
  "valid_until": "2025-10-16",
  "qr_code": "encrypted_base64_data"
}
```

**Sécurité QR Code:**
- Cryptage AES-256
- Signature numérique médecin
- Timestamp + expiration
- One-time use flag
- Audit trail complet

---

## 📖 SCÉNARIOS D'UTILISATION DÉTAILLÉS

### Scénario 1: Symptômes Mineurs (Rhume)

**Acteur**: Marie, 28 ans, village rural

**Situation**: Nez qui coule, mal de gorge depuis 2 jours

**Flux:**

1. **T+0min**: Marie ouvre l'app IA2Good
2. **T+1min**: Sélectionne "Analyser mes symptômes"
3. **T+2min**: Remplit formulaire:
   - Symptômes: "nez qui coule", "mal de gorge", "fatigue"
   - Sévérité: 4/10
   - Durée: 48 heures
   - Température: 37.8°C

4. **T+2min30s**: IA analyse instantanée
   ```
   Résultat:
   - Condition probable: Rhume commun (70%)
   - Alternatives: Allergie (20%), Grippe (10%)
   - Urgence: ROUTINE
   - Recommandations:
     * Repos et hydratation
     * Paracétamol pour fièvre
     * Consulter si aggravation >3 jours
   ```

5. **T+3min**: Marie reçoit recommandations + option consultation si besoin

**Outcome**: Pas de consultation nécessaire, guidance auto-soin

---

### Scénario 2: Condition Urgente (Douleur Thoracique)

**Acteur**: Ahmed, 55 ans, antécédents cardiaques

**Situation**: Douleur thoracique soudaine, essoufflement

**Flux:**

1. **T+0min**: Ahmed signale symptômes
2. **T+0min30s**: IA détecte mots-clés critiques: "chest pain", "difficulty breathing"
3. **T+0min45s**: **ALERTE URGENCE**
   ```
   ⚠️ URGENCE MÉDICALE DÉTECTÉE
   
   Symptômes indiquent possible urgence cardiaque.
   
   ACTIONS IMMÉDIATES:
   1. Appelez le 15 (SAMU) MAINTENANT
   2. Ne conduisez PAS vous-même
   3. Asseyez-vous et restez calme
   4. Si douleur persiste, mâchez 1 aspirine 300mg
   ```

4. **T+1min**: Système appelle automatiquement services urgence (avec consentement)
5. **T+1min30s**: Envoi localisation GPS aux secours
6. **T+2min**: Contact proche d'urgence (de son profil)
7. **T+5min**: Ambulance en route

**Outcome**: Prise en charge urgence, pas de perte de temps

---

### Scénario 3: Analyse Image Dermatologique

**Acteur**: Sophie, 42 ans, tache suspecte sur le bras

**Situation**: Grain de beauté changé d'aspect

**Flux:**

1. **T+0min**: Sophie prend photo avec son smartphone
2. **T+1min**: Upload dans MedCare-AI
3. **T+1min15s**: Validation qualité image (netteté, éclairage, distance)
4. **T+1min30s**: Analyse CNN ResNet50
   ```
   Analyse IA:
   - Type détecté: Lésion pigmentée
   - Asymétrie: Oui (score 0.7)
   - Bords irréguliers: Oui (score 0.6)
   - Couleur variable: Oui (score 0.8)
   - Diamètre: ~6mm
   
   ⚠️ CRITÈRES ABCD MELANOME PRÉSENTS
   
   Confiance mélanome: 75%
   RECOMMANDATION: Consultation dermatologue URGENT
   ```

5. **T+2min**: Système propose automatiquement consultation dermatologue
6. **T+3min**: Sophie accepte → matching dermatologue disponible
7. **T+5min**: Dr. Laurent (dermatologue) notifié + accès image
8. **T+10min**: Consultation vidéo démarre
9. **T+25min**: Dr. Laurent confirme suspicion, ordonne biopsie
10. **T+26min**: Prescription électronique + rendez-vous biopsie envoyés

**Outcome**: Détection précoce potentiel mélanome, prise en charge rapide

---

### Scénario 4: Consultation Routine avec Prescription

**Acteur**: Jean, 65 ans, renouvellement traitement hypertension

**Situation**: Ordonnance expirée, besoin renouvellement

**Flux:**

1. **T+0min**: Jean demande consultation renouvellement
2. **T+1min**: Système vérifie historique médical:
   - Dernière consultation: 6 mois
   - Traitement actuel: Amlodipine 5mg
   - Tension dernière mesure: 135/85

3. **T+2min**: Matching médecin généraliste → Dr. Dupont disponible
4. **T+5min**: Consultation vidéo démarre
5. **T+8min**: Dr. Dupont pose questions:
   - Effets secondaires?
   - Observance traitement?
   - Mesures tension récentes?

6. **T+12min**: Jean partage mesures tension (photo du tensiomètre)
7. **T+15min**: Dr. Dupont satisfait, renouvelle prescription
8. **T+16min**: Génération prescription électronique:
   ```
   Médicament: Amlodipine 5mg
   Posologie: 1 comprimé matin
   Durée: 3 mois (90 jours)
   QR Code: [encrypted_prescription_data]
   ```

9. **T+17min**: Jean reçoit:
   - Prescription PDF
   - Prescription QR code
   - SMS/email confirmation

10. **T+30min**: Jean va à la pharmacie locale
11. **T+32min**: Pharmacien scanne QR code
12. **T+32min30s**: Système valide:
    - Prescription authentique ✓
    - Date valide ✓
    - Pas encore distribuée ✓
    - Pharmacien autorisé ✓

13. **T+33min**: Pharmacien délivre médicament
14. **T+33min30s**: Système marque prescription "dispensed"

**Outcome**: Renouvellement fluide sans déplacement long, sécurisé

---

### Scénario 5: Urgence Pédiatrique avec Parents

**Acteur**: Emma, 18 mois, parents Paul & Lisa

**Situation**: Fièvre élevée 39.5°C, pleurs inconsolables

**Flux:**

1. **T+0min**: Lisa (mère) signale symptômes bébé
2. **T+1min**: IA détecte:
   - Patient: enfant <2 ans (haut risque)
   - Fièvre élevée: 39.5°C
   - Durée: 4 heures
   - Comportement: irritabilité

3. **T+1min30s**: **URGENCE PÉDIATRIQUE**
   ```
   ⚠️ CONSULTATION PÉDIATRE URGENTE REQUISE
   
   Fièvre élevée chez nourrisson nécessite évaluation rapide.
   
   EN ATTENDANT:
   - Donnez Paracétamol (dose selon poids)
   - Déshabillez légèrement
   - Hydratation fréquente
   - Surveillance température
   
   Pédiatre contacté - consultation dans 5 minutes
   ```

4. **T+2min**: Dr. Martin (pédiatre de garde) notifié URGENT
5. **T+7min**: Consultation vidéo démarre (priorité sur consultations routine)
6. **T+10min**: Dr. Martin examine via vidéo:
   - Demande vérifier raideur nuque
   - Vérifier éruptions cutanées
   - Observer respiration

7. **T+15min**: Diagnostic probable: Infection virale
8. **T+16min**: Dr. Martin:
   - Rassure parents
   - Prescrit Paracétamol dosage exact
   - Explique signes aggravation
   - Programme suivi téléphonique 4h

9. **T+17min**: Prescription pédiatrique envoyée:
   ```
   Paracétamol suspension 120mg/5ml
   Dose: 5ml (120mg) toutes les 6h si fièvre >38°C
   Maximum: 4 doses/24h
   Durée: 3 jours
   
   ⚠️ SIGNES ALARME (aller urgences):
   - Fièvre >40°C
   - Convulsions
   - Raideur nuque
   - Léthargie extrême
   ```

10. **T+4h**: Appel suivi automatique
11. **T+4h+2min**: Lisa confirme amélioration (fièvre à 38°C)

**Outcome**: Urgence pédiatrique gérée rapidement, parents rassurés, évité déplacement urgent

---

## 🧠 LOGIQUES MÉTIER

### 1. Algorithme Analyse Symptômes

```python
class SymptomAnalyzer:
    """
    Algorithme multi-étapes pour analyse symptômes
    """
    
    def analyze(self, symptoms_input):
        # Étape 1: NLP - Extraction entités
        entities = self.extract_medical_entities(symptoms_input)
        # Résultat: {symptom: "headache", location: "frontal", severity: 7}
        
        # Étape 2: Normalisation vocabulaire médical
        normalized = self.normalize_medical_terms(entities)
        # "mal de tête" → "headache" (ICD-10: R51)
        
        # Étape 3: Vectorisation
        features = self.vectorize(normalized)
        # TF-IDF: [0.2, 0.8, 0.1, ..., 0.0] (300 dimensions)
        
        # Étape 4: Classification ML
        predictions = self.ml_model.predict_proba(features)
        # [[0.45, 0.30, 0.25], ...] pour chaque condition
        
        # Étape 5: Ranking conditions
        top_conditions = self.rank_conditions(predictions, entities)
        
        # Étape 6: Calcul urgence
        urgency = self.calculate_urgency(entities, top_conditions)
        
        # Étape 7: Génération recommandations
        recommendations = self.generate_recommendations(urgency, top_conditions)
        
        # Étape 8: Questions suivi
        follow_up = self.generate_follow_up_questions(top_conditions)
        
        return {
            "conditions": top_conditions,
            "urgency": urgency,
            "recommendations": recommendations,
            "follow_up_questions": follow_up
        }
```

### 2. Calcul Niveau d'Urgence

```python
def calculate_urgency(symptoms, patient_context):
    """
    Score urgence: 0-100
    
    Facteurs:
    - Symptômes critiques (poids élevé)
    - Sévérité (1-10 scale)
    - Durée symptômes
    - Vitesse progression
    - Âge patient
    - Conditions chroniques
    - Médicaments actuels
    """
    
    score = 0
    
    # Symptômes critiques (red flags)
    RED_FLAGS = {
        "chest_pain": 90,
        "difficulty_breathing": 85,
        "severe_bleeding": 95,
        "loss_consciousness": 100,
        "severe_head_injury": 95,
        "stroke_symptoms": 100,
        "anaphylaxis": 100
    }
    
    for symptom, weight in RED_FLAGS.items():
        if symptom in symptoms:
            score = max(score, weight)
    
    # Sévérité subjective
    severity = symptoms.get("severity", 5)
    score += severity * 5  # 1-10 → 5-50 points
    
    # Durée (priorité si aigu)
    duration_hours = symptoms.get("duration_hours", 0)
    if duration_hours < 2:
        score += 20  # Début brutal = plus urgent
    elif duration_hours < 24:
        score += 10
    
    # Âge (vulnérabilité)
    age = patient_context.get("age", 30)
    if age < 2:
        score += 25  # Nourrissons
    elif age < 12:
        score += 15  # Enfants
    elif age > 65:
        score += 15  # Aînés
    
    # Conditions chroniques
    if patient_context.get("chronic_conditions"):
        score += 10
    
    # Mapping score → catégorie
    if score >= 80:
        return "emergency"
    elif score >= 60:
        return "urgent"
    elif score >= 30:
        return "routine"
    else:
        return "monitor"
```

### 3. Matching Médecin Optimal

```python
def find_best_doctor(requirements):
    """
    Algorithme scoring multi-critères
    """
    
    # Filtrage initial
    candidates = Doctor.query.filter(
        Doctor.specialty == requirements.specialty,
        Doctor.is_available == True,
        Doctor.languages.contains(requirements.language)
    ).all()
    
    # Scoring chaque candidat
    scored = []
    for doctor in candidates:
        score = 0
        
        # 1. Rating (40%)
        score += doctor.rating * 40  # 0-5 stars → 0-200
        
        # 2. Temps réponse (30%)
        avg_response = doctor.avg_response_time_minutes
        response_score = max(0, 30 - avg_response)  # Moins c'est mieux
        score += response_score
        
        # 3. Expertise symptômes (20%)
        symptom_match = calculate_symptom_expertise_match(
            doctor.specialties,
            requirements.symptoms
        )
        score += symptom_match * 20
        
        # 4. Distance (10% si in-person)
        if requirements.consultation_type == "in_person":
            distance_km = calculate_distance(
                requirements.patient_location,
                doctor.location
            )
            distance_score = max(0, 10 - distance_km/10)
            score += distance_score
        
        # 5. Bonus patient satisfaction
        if doctor.patient_satisfaction > 0.9:
            score += 10
        
        scored.append((doctor, score))
    
    # Tri décroissant par score
    scored.sort(key=lambda x: x[1], reverse=True)
    
    return scored[0][0] if scored else None
```

### 4. Validation Prescription Pharmacie

```python
def verify_prescription_qr(qr_code_data, pharmacy_id):
    """
    Validation multi-niveaux prescription
    """
    
    # 1. Décryptage
    try:
        decrypted = decrypt_aes256(qr_code_data, ENCRYPTION_KEY)
        prescription_data = json.loads(decrypted)
    except:
        return {"valid": False, "error": "Invalid QR code"}
    
    # 2. Vérification signature
    signature_valid = verify_digital_signature(
        prescription_data,
        prescription_data["signature"],
        prescription_data["doctor_public_key"]
    )
    if not signature_valid:
        return {"valid": False, "error": "Invalid signature"}
    
    # 3. Vérification expiration
    expiry = datetime.fromisoformat(prescription_data["valid_until"])
    if datetime.now() > expiry:
        return {"valid": False, "error": "Prescription expired"}
    
    # 4. Vérification pas déjà distribuée
    prescription = Prescription.query.get(prescription_data["id"])
    if prescription.dispensed:
        return {
            "valid": False,
            "error": "Already dispensed",
            "dispensed_at": prescription.dispensed_at,
            "dispensed_by": prescription.dispensed_pharmacy
        }
    
    # 5. Vérification pharmacie autorisée
    pharmacy = Pharmacy.query.get(pharmacy_id)
    if not pharmacy.is_authorized:
        return {"valid": False, "error": "Pharmacy not authorized"}
    
    # 6. Vérification médicaments disponibles
    medications_available = check_medication_stock(
        pharmacy_id,
        prescription_data["medications"]
    )
    
    # 7. Tout OK
    return {
        "valid": True,
        "prescription_id": prescription_data["id"],
        "patient": prescription_data["patient_info"],
        "doctor": prescription_data["doctor_info"],
        "medications": prescription_data["medications"],
        "issued_date": prescription_data["created_at"],
        "medications_available": medications_available
    }
```

### 5. Analyse Image CNN

```python
class MedicalImageAnalyzer:
    """
    Pipeline analyse images médicales
    """
    
    def analyze_skin_condition(self, image_path):
        """
        Analyse condition cutanée avec ResNet50
        """
        
        # 1. Chargement et prétraitement
        img = load_image(image_path)
        img = resize_image(img, (224, 224))
        img = normalize_pixels(img)  # 0-255 → 0-1
        
        # 2. Inférence modèle
        predictions = self.skin_model.predict(np.array([img]))
        
        # 3. Post-traitement
        class_names = ["eczema", "psoriasis", "acne", "melanoma", "rash", "burn"]
        results = [
            {"class": name, "confidence": float(pred)}
            for name, pred in zip(class_names, predictions[0])
        ]
        results.sort(key=lambda x: x["confidence"], reverse=True)
        
        # 4. Grad-CAM pour visualisation
        heatmap = generate_gradcam(self.skin_model, img)
        
        # 5. Vérification critères ABCD mélanome
        if results[0]["class"] == "melanoma":
            abcd_score = self.check_melanoma_abcd_criteria(img)
            results[0]["abcd_analysis"] = abcd_score
        
        # 6. Génération recommandations
        top_class = results[0]["class"]
        confidence = results[0]["confidence"]
        
        if top_class == "melanoma" and confidence > 0.6:
            urgency = "urgent"
            recommendation = "Consultation dermatologue urgent recommandée"
        elif confidence > 0.8:
            urgency = "routine"
            recommendation = f"Probable {top_class}. Consultation recommandée."
        else:
            urgency = "monitor"
            recommendation = "Image peu claire. Recommandez consultation si persiste."
        
        return {
            "predictions": results,
            "heatmap": heatmap,
            "urgency": urgency,
            "recommendation": recommendation,
            "medical_disclaimer": "Ceci est une analyse IA préliminaire..."
        }
    
    def check_melanoma_abcd_criteria(self, image):
        """
        Critères ABCD du mélanome:
        A - Asymétrie
        B - Bords irréguliers
        C - Couleur variable
        D - Diamètre >6mm
        """
        
        # Segmentation lésion
        mask = segment_lesion(image)
        
        # A - Asymétrie
        asymmetry_score = calculate_asymmetry(mask)
        
        # B - Bords
        border_score = calculate_border_irregularity(mask)
        
        # C - Couleur
        color_score = calculate_color_variation(image, mask)
        
        # D - Diamètre (besoin info échelle)
        diameter_mm = estimate_diameter(mask)
        
        return {
            "asymmetry": asymmetry_score > 0.5,
            "border_irregular": border_score > 0.5,
            "color_varied": color_score > 0.5,
            "diameter_mm": diameter_mm,
            "abcd_positive": sum([
                asymmetry_score > 0.5,
                border_score > 0.5,
                color_score > 0.5,
                diameter_mm > 6
            ]) >= 2
        }
```

---

## 📊 MODÈLES DE DONNÉES

### Structure Complète

```
PATIENT (utilisateur médical)
  ├── id: UUID
  ├── user_id: UUID (lien vers IA2Good users)
  ├── birth_date: Date
  ├── gender: String
  ├── blood_type: String
  ├── height_cm: Integer
  ├── weight_kg: Float
  ├── allergies: Array[String]
  ├── chronic_conditions: Array[String]
  ├── current_medications: JSONB
  ├── emergency_contact: JSONB
  └── insurance_info: JSONB
  
SYMPTOM_REPORT (rapport symptômes)
  ├── id: UUID
  ├── patient_id: UUID → PATIENT
  ├── symptoms: JSONB
  │   └── exemple: {
  │         "pain": {"location": "abdomen", "severity": 7, "type": "sharp"},
  │         "fever": {"temperature": 38.5, "duration_hours": 12}
  │       }
  ├── severity: Integer (1-10)
  ├── duration_hours: Integer
  ├── body_parts: Array[String]
  ├── images: Array[String] (URLs)
  ├── ai_analysis: JSONB
  │   └── {
  │         "top_conditions": [...],
  │         "urgency": "routine",
  │         "recommendations": [...]
  │       }
  └── created_at: Timestamp

DIAGNOSIS (diagnostic)
  ├── id: UUID
  ├── symptom_report_id: UUID → SYMPTOM_REPORT
  ├── condition_name: String
  ├── confidence: Float (0-1)
  ├── icd10_code: String
  ├── urgency: Enum (emergency/urgent/routine/monitor)
  ├── recommendations: Text
  ├── differential_diagnoses: JSONB
  └── created_at: Timestamp

CONSULTATION (télémédecine)
  ├── id: UUID
  ├── patient_id: UUID → PATIENT
  ├── doctor_id: UUID (lien vers users avec role doctor)
  ├── symptom_report_id: UUID → SYMPTOM_REPORT (optionnel)
  ├── type: Enum (video/chat/phone/in_person)
  ├── status: Enum (scheduled/in_progress/completed/cancelled/no_show)
  ├── scheduled_at: Timestamp
  ├── started_at: Timestamp
  ├── ended_at: Timestamp
  ├── duration_minutes: Integer
  ├── notes: Text (notes médecin)
  ├── diagnosis: Text
  ├── amount: Decimal (coût consultation)
  ├── created_at: Timestamp
  └── updated_at: Timestamp

PRESCRIPTION (ordonnance)
  ├── id: UUID
  ├── consultation_id: UUID → CONSULTATION
  ├── patient_id: UUID → PATIENT
  ├── doctor_id: UUID
  ├── medications: JSONB
  │   └── [
  │         {
  │           "name": "Amoxicillin",
  │           "dosage": "500mg",
  │           "frequency": "3x daily",
  │           "duration_days": 7,
  │           "instructions": "Take with food"
  │         }
  │       ]
  ├── instructions: Text
  ├── valid_until: Date
  ├── qr_code: Text (encrypted)
  ├── dispensed: Boolean
  └── created_at: Timestamp

MEDICAL_IMAGE (image médicale)
  ├── id: UUID
  ├── patient_id: UUID → PATIENT
  ├── symptom_report_id: UUID → SYMPTOM_REPORT (optionnel)
  ├── image_type: String (skin/xray/mri/ct_scan)
  ├── image_url: String
  ├── ai_analysis: JSONB
  │   └── {
  │         "predictions": [
  │           {"class": "melanoma", "confidence": 0.75},
  │           {"class": "nevus", "confidence": 0.20}
  │         ],
  │         "heatmap_url": "...",
  │         "recommendation": "..."
  │       }
  └── created_at: Timestamp

VIDEO_SESSION (session WebRTC)
  ├── id: UUID
  ├── consultation_id: UUID → CONSULTATION
  ├── room_id: String (unique)
  ├── provider: String (twilio/jitsi/custom)
  ├── session_data: JSONB
  ├── started_at: Timestamp
  ├── ended_at: Timestamp
  └── duration_minutes: Integer
```

### Relations et Contraintes

```sql
-- Relations clés
SYMPTOM_REPORT.patient_id → PATIENT.id (CASCADE)
DIAGNOSIS.symptom_report_id → SYMPTOM_REPORT.id (CASCADE)
CONSULTATION.patient_id → PATIENT.id (CASCADE)
CONSULTATION.symptom_report_id → SYMPTOM_REPORT.id (optional)
PRESCRIPTION.consultation_id → CONSULTATION.id (CASCADE)
PRESCRIPTION.patient_id → PATIENT.id (CASCADE)
MEDICAL_IMAGE.patient_id → PATIENT.id (CASCADE)
VIDEO_SESSION.consultation_id → CONSULTATION.id (CASCADE)

-- Contraintes
CHECK (severity BETWEEN 1 AND 10)
CHECK (confidence BETWEEN 0 AND 1)
CHECK (urgency IN ('emergency', 'urgent', 'routine', 'monitor'))
CHECK (consultation_type IN ('video', 'chat', 'phone', 'in_person'))
CHECK (consultation_status IN ('scheduled', 'in_progress', 'completed', 'cancelled', 'no_show'))
UNIQUE (qr_code)  -- QR codes uniques

-- Indexes pour performance
CREATE INDEX idx_symptoms_patient_created ON medcare_symptom_reports(patient_id, created_at DESC);
CREATE INDEX idx_consultations_doctor_status ON medcare_consultations(doctor_id, status);
CREATE INDEX idx_consultations_scheduled ON medcare_consultations(scheduled_at) WHERE status = 'scheduled';
CREATE INDEX idx_prescriptions_qr ON medcare_prescriptions(qr_code);
```

---

## 🔒 SÉCURITÉ ET CONFORMITÉ

### HIPAA Compliance

**Health Insurance Portability and Accountability Act** - Loi US protection données médicales

#### Exigences Techniques:

1. **Cryptage au Repos**
   ```python
   # PostgreSQL encryption
   # Colonnes sensibles cryptées AES-256
   CREATE EXTENSION IF NOT EXISTS pgcrypto;
   
   # Exemple insertion données cryptées
   INSERT INTO medcare_patients (name, ssn_encrypted)
   VALUES ('John Doe', pgp_sym_encrypt('123-45-6789', 'encryption_key'));
   ```

2. **Cryptage en Transit**
   - TLS 1.3 minimum pour toutes communications
   - Certificats SSL valides
   - WebRTC encrypted (DTLS-SRTP)

3. **Audit Logging**
   ```python
   class MedicalAuditLog:
       """
       Log TOUTES les accès données médicales
       """
       def log_access(self, user_id, resource_type, resource_id, action):
           log_entry = {
               "timestamp": datetime.now(),
               "user_id": user_id,
               "ip_address": request.remote_addr,
               "resource": f"{resource_type}:{resource_id}",
               "action": action,  # read/write/delete
               "success": True
           }
           AuditLog.create(log_entry)
   ```

4. **Rétention Données**
   - Minimum 7 ans pour dossiers médicaux
   - Politique suppression après expiration
   - Anonymisation pour analytics

5. **Contrôle Accès**
   ```python
   RBAC_PERMISSIONS = {
       "patient": ["read_own", "create_symptom", "read_own_prescriptions"],
       "doctor": ["read_assigned", "create_diagnosis", "create_prescription"],
       "pharmacist": ["verify_prescription", "mark_dispensed"],
       "admin": ["*"]
   }
   ```

### GDPR Compliance

**General Data Protection Regulation** - Règlement EU protection données

#### Droits Patients:

1. **Droit d'Accès**
   - API: `GET /medcare/patients/{id}/data-export`
   - Format: JSON complet de toutes données

2. **Droit à l'Oubli**
   ```python
   async def delete_patient_data(patient_id):
       """
       Suppression complète données patient (GDPR)
       Attention: Exception pour données médicales légalement requises
       """
       # Anonymiser plutôt que supprimer (légalement requis)
       patient = await Patient.get(patient_id)
       patient.name = f"DELETED_USER_{patient_id}"
       patient.email = f"deleted_{patient_id}@anonymized.local"
       patient.phone = None
       patient.address = None
       # Garder données médicales anonymisées
       await patient.save()
   ```

3. **Droit à la Portabilité**
   - Export données format machine-readable
   - JSON, CSV, PDF

4. **Consentement Explicite**
   ```python
   class Consent:
       """
       Gestion consentements GDPR
       """
       patient_id: UUID
       consent_type: str  # data_processing, ai_analysis, video_recording
       granted: bool
       granted_at: datetime
       revoked_at: Optional[datetime]
       ip_address: str  # Preuve consentement
   ```

### Sécurité API

```python
# JWT Authentication
@router.post("/medcare/symptoms/report")
async def report_symptoms(
    symptom_data: SymptomReportCreate,
    current_user: User = Depends(get_authenticated_user),  # JWT vérifié
    db: Session = Depends(get_db)
):
    # Vérifier user est le patient ou son médecin
    if current_user.id != symptom_data.patient_id:
        if not current_user.is_doctor_of(symptom_data.patient_id):
            raise HTTPException(403, "Not authorized")
    
    # Rate limiting
    await check_rate_limit(current_user.id, "symptom_report", max=10, window=3600)
    
    # Validation input
    validate_symptom_data(symptom_data)
    
    # Sanitization
    symptom_data = sanitize_medical_input(symptom_data)
    
    # Processing...
```

---

## 🔗 INTÉGRATIONS

### 1. Avec IA2Good Core

```python
# Authentification unifiée
async def get_current_user(token: str = Depends(oauth2_scheme)):
    """
    Valider JWT émis par IA2Good auth service
    """
    try:
        payload = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITHM])
        user_id = payload.get("sub")
        
        # Appel API IA2Good pour infos utilisateur
        async with httpx.AsyncClient() as client:
            response = await client.get(
                f"{IA2GOOD_API_URL}/users/{user_id}",
                headers={"Authorization": f"Bearer {token}"}
            )
            user_data = response.json()
        
        return user_data
    except:
        raise HTTPException(401, "Invalid authentication")

# Profil patient lié à user IA2Good
async def get_or_create_patient_profile(user_id: UUID):
    """
    Créer profil médical si première utilisation MedCare
    """
    patient = await Patient.get_by_user_id(user_id)
    if not patient:
        patient = await Patient.create({
            "user_id": user_id,
            # Données de base du user IA2Good
        })
    return patient
```

### 2. Avec Service Notifications

```python
# Notification nouveau diagnostic
async def notify_patient_diagnosis(patient_id: UUID, diagnosis: Diagnosis):
    """
    Envoyer notification via service notifications IA2Good
    """
    notification_data = {
        "recipient_id": patient_id,
        "type": "medical_diagnosis",
        "priority": "high" if diagnosis.urgency in ["emergency", "urgent"] else "normal",
        "channels": ["push", "email"],
        "title": "Nouvelle Analyse de Symptômes",
        "body": f"Votre analyse est prête: {diagnosis.condition_name}",
        "data": {
            "diagnosis_id": str(diagnosis.id),
            "urgency": diagnosis.urgency,
            "action_url": f"/medcare/diagnosis/{diagnosis.id}"
        }
    }
    
    async with httpx.AsyncClient() as client:
        await client.post(
            f"{NOTIFICATIONS_SERVICE_URL}/notifications/send",
            json=notification_data
        )

# Rappel consultation programmée
async def schedule_consultation_reminder(consultation: Consultation):
    """
    Programmer rappel 1h avant consultation
    """
    reminder_time = consultation.scheduled_at - timedelta(hours=1)
    
    await schedule_notification(
        send_at=reminder_time,
        recipient_id=consultation.patient_id,
        type="consultation_reminder",
        title="Consultation dans 1 heure",
        body=f"Votre consultation avec Dr. {consultation.doctor.name} commence bientôt"
    )
```

### 3. Avec Service Media

```python
# Upload image médicale
async def upload_medical_image(file: UploadFile, patient_id: UUID):
    """
    Upload via service media avec optimisations médicales
    """
    
    # Validation format
    if file.content_type not in ["image/jpeg", "image/png"]:
        raise HTTPException(400, "Format non supporté")
    
    # Upload vers media service
    async with httpx.AsyncClient() as client:
        response = await client.post(
            f"{MEDIA_SERVICE_URL}/media/upload",
            files={"file": (file.filename, file.file, file.content_type)},
            data={
                "type": "medical_image",
                "owner_id": str(patient_id),
                "private": "true",  # Images médicales = privées
                "compression": "lossless"  # Pas de perte qualité
            }
        )
        
        media_data = response.json()
    
    # Créer record medical_image
    medical_image = await MedicalImage.create({
        "patient_id": patient_id,
        "image_type": "skin",  # À déterminer
        "image_url": media_data["url"],
        "image_id": media_data["id"]  # Référence vers media service
    })
    
    return medical_image

# Traitement image pour analyse IA
async def process_for_ml_analysis(image_url: str):
    """
    Demander versions optimisées pour ML
    """
    async with httpx.AsyncClient() as client:
        response = await client.post(
            f"{MEDIA_SERVICE_URL}/media/transform",
            json={
                "source_url": image_url,
                "transformations": [
                    {"type": "resize", "width": 224, "height": 224},
                    {"type": "format", "format": "jpeg"},
                    {"type": "normalize", "mean": [0.485, 0.456, 0.406]}
                ]
            }
        )
        return response.json()["transformed_url"]
```

### 4. Avec Services Externes

```python
# Twilio pour WebRTC
class TwilioWebRTCService:
    """
    Intégration Twilio Video pour consultations
    """
    
    def create_video_room(self, consultation_id: UUID):
        """
        Créer room Twilio pour consultation
        """
        from twilio.rest import Client
        
        client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
        
        room = client.video.rooms.create(
            unique_name=f"consultation_{consultation_id}",
            type="group",  # Peut inclure médecin + patient + interprète
            max_participants=3,
            record_participants_on_connect=False  # Seulement si consentement
        )
        
        return {
            "room_id": room.sid,
            "room_name": room.unique_name
        }
    
    def generate_access_token(self, room_name: str, user_id: UUID, user_name: str):
        """
        Générer token accès pour participant
        """
        from twilio.jwt.access_token import AccessToken
        from twilio.jwt.access_token.grants import VideoGrant
        
        token = AccessToken(
            TWILIO_ACCOUNT_SID,
            TWILIO_API_KEY,
            TWILIO_API_SECRET,
            identity=str(user_id)
        )
        
        grant = VideoGrant(room=room_name)
        token.add_grant(grant)
        
        return token.to_jwt()

# Stripe pour paiements consultations
async def process_consultation_payment(consultation: Consultation):
    """
    Traiter paiement consultation via Stripe
    """
    import stripe
    stripe.api_key = STRIPE_SECRET_KEY
    
    payment_intent = stripe.PaymentIntent.create(
        amount=int(consultation.amount * 100),  # Centimes
        currency="eur",
        metadata={
            "consultation_id": str(consultation.id),
            "patient_id": str(consultation.patient_id),
            "doctor_id": str(consultation.doctor_id)
        }
    )
    
    return payment_intent.client_secret
```

---

## 📈 MÉTRIQUES ET MONITORING

### KPIs Clés

```python
class MedCareMetrics:
    """
    Métriques business et techniques
    """
    
    # Business KPIs
    total_symptom_reports: Counter
    total_diagnoses: Counter
    total_consultations: Counter
    total_prescriptions: Counter
    
    # Quality KPIs
    ai_accuracy_rate: Gauge  # Comparaison IA vs médecin final
    patient_satisfaction: Histogram
    doctor_response_time: Histogram
    consultation_duration: Histogram
    
    # Technical KPIs
    api_response_time: Histogram
    ml_inference_time: Histogram
    video_quality_score: Gauge
    database_query_time: Histogram
    
    # Compliance KPIs
    audit_log_completeness: Gauge  # 100% = tous accès loggés
    encryption_coverage: Gauge
    consent_coverage: Gauge
```

### Alertes Critiques

```python
# Alert si urgence non traitée
if urgency == "emergency" and not consultation_scheduled:
    alert(
        severity="critical",
        message=f"Emergency case {report_id} not handled",
        notify=["on_call_doctor", "medical_supervisor"]
    )

# Alert si temps réponse trop long
if avg_doctor_response_time > 10:  # minutes
    alert(
        severity="warning",
        message="Doctor response time degraded",
        notify=["operations_team"]
    )

# Alert si ML accuracy drop
if ai_vs_doctor_agreement < 0.7:
    alert(
        severity="warning",
        message="ML model accuracy dropped below threshold",
        notify=["ml_team", "medical_director"]
    )
```

---

## ✅ CHECKLIST IMPLÉMENTATION

### Phase 1: Foundation (Actuel → +1 semaine)
- [x] Schéma base de données
- [x] Modèles Pydantic
- [x] Structure API routes
- [ ] Connexion PostgreSQL réelle
- [ ] JWT authentication intégré
- [ ] Audit logging actif
- [ ] Tests unitaires base

### Phase 2: Core Features (+2 semaines)
- [ ] Analyse symptômes ML complète
- [ ] Calcul urgence sophistiqué
- [ ] Matching médecins algorithme
- [ ] CRUD complet patients
- [ ] CRUD complet consultations
- [ ] Prescriptions électroniques
- [ ] Tests intégration

### Phase 3: AI/ML (+2 semaines)
- [ ] Training symptom classifier
- [ ] Training skin condition model
- [ ] Training X-ray analyzer
- [ ] Model serving infrastructure
- [ ] Model monitoring
- [ ] A/B testing framework

### Phase 4: WebRTC (+1 semaine)
- [ ] Twilio integration
- [ ] Video room management
- [ ] Recording avec consentement
- [ ] Quality monitoring
- [ ] Tests WebRTC

### Phase 5: Security (+1 semaine)
- [ ] HIPAA compliance audit
- [ ] GDPR compliance audit
- [ ] Encryption at rest
- [ ] Penetration testing
- [ ] Security documentation

### Phase 6: Integration (+1 semaine)
- [ ] IA2Good auth integration
- [ ] Notifications integration
- [ ] Media service integration
- [ ] Payment processing
- [ ] End-to-end tests

---

## 📚 RÉFÉRENCES

- **HIPAA**: https://www.hhs.gov/hipaa
- **GDPR**: https://gdpr.eu
- **ICD-10**: https://www.who.int/classifications/icd
- **WebRTC**: https://webrtc.org
- **Twilio Video**: https://www.twilio.com/video
- **FastAPI**: https://fastapi.tiangolo.com
- **scikit-learn**: https://scikit-learn.org
- **TensorFlow**: https://www.tensorflow.org

---

**Document maintenu par**: Équipe Développement IA2Good  
**Dernière révision**: 9 octobre 2025  
**Version**: 1.0.0

