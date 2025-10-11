# 🌐 IA2GOOD - Architecture Orchestrée avec Accessibilité Universelle

## 📋 Vue d'Ensemble

Architecture microservices avec orchestration centralisée et accessibilité intégrée pour tous les modules.

```
┌─────────────────────────────────────────────────────────┐
│         ORCHESTRATEUR CENTRAL (Port 8003)               │
│  ♿ Services Accessibilité | 📊 Analytics Agrégées      │
│  🔐 Auth Partagée (futur) | 🌍 Langues (futur IACHERIE)│
└─────────────────────────────────────────────────────────┘
              ↓                ↓                ↓
    ┌─────────────┐  ┌─────────────┐  ┌─────────────┐
    │  MedCare AI │  │  IA2GOOD    │  │  EduVerify  │
    │  Port 8000  │  │  Volunteer  │  │  Port 8002  │
    │             │  │  Port 8001  │  │  + Chatroom │
    └─────────────┘  └─────────────┘  └─────────────┘
```

---

## 🚀 Démarrage Rapide

### 1. Démarrer l'Orchestrateur (OBLIGATOIRE EN PREMIER)

```bash
cd /workspaces/ia2good/microservices/shared/orchestrator
pip install -r requirements.txt
python main.py
```

**✅ Vérifier:** http://localhost:8003/orchestrator/docs

### 2. Démarrer EduVerify avec Chatroom

```bash
cd /workspaces/ia2good/microservices/eduverify
uvicorn main:app --host 0.0.0.0 --port 8002 --reload
```

**✅ Vérifier:** http://localhost:8002/docs

### 3. Démarrer IA2GOOD/Volunteer (Déjà 100% fonctionnel)

```bash
cd /workspaces/ia2good/microservices/ia2good
uvicorn main:app --host 0.0.0.0 --port 8001 --reload
```

**✅ Vérifier:** http://localhost:8001/docs

### 4. Démarrer MedCare (Optionnel)

```bash
cd /workspaces/ia2good/microservices/medcare-ai
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

**✅ Vérifier:** http://localhost:8000/docs

---

## ♿ Services d'Accessibilité

### Pour Utilisateurs Aveugles 👁️

1. **Text-to-Speech (TTS)**
   ```bash
   POST http://localhost:8003/orchestrator/accessibility/tts
   {
     "text": "Bienvenue sur la plateforme éducative",
     "language": "fr",
     "voice": "female",
     "speed": 1.0
   }
   ```

2. **Optimisation Screen Reader**
   ```bash
   POST http://localhost:8003/orchestrator/accessibility/optimize-screen-reader
   ```

3. **Audio Descriptions**
   ```bash
   POST http://localhost:8003/orchestrator/accessibility/audio-description
   ```

### Pour Utilisateurs Sourds 🔇

1. **Captions Automatiques**
   ```bash
   POST http://localhost:8003/orchestrator/accessibility/captions
   {
     "video_url": "https://example.com/lecture.mp4",
     "language": "fr",
     "format": "srt"
   }
   ```

2. **Alertes Visuelles**
   ```bash
   POST http://localhost:8003/orchestrator/accessibility/visual-alert
   {
     "alert_type": "emergency",
     "message": "Nouvelle urgence détectée",
     "priority": "urgent"
   }
   ```

3. **Transcription Temps Réel (dans chatroom)**
   - Activé automatiquement avec paramètre `captions=true`

---

## 💬 Chatroom Éducatif EduVerify

### WebSocket Connection

```javascript
// Utilisateur standard
ws://localhost:8002/ws/chatroom?room_id=math_101&user_id=user1&user_name=Alice

// Utilisateur aveugle (screen reader)
ws://localhost:8002/ws/chatroom?room_id=math_101&user_id=user2&user_name=Bob&screen_reader=true

// Utilisateur sourd (captions + alertes visuelles)
ws://localhost:8002/ws/chatroom?room_id=math_101&user_id=user3&user_name=Charlie&captions=true&visual_alerts=true
```

### Types de Messages

#### 1. Message Texte Standard
```json
{
  "type": "message",
  "content": "Quelqu'un peut m'expliquer le théorème de Pythagore?",
  "message_type": "text",
  "language": "fr"
}
```

#### 2. Message Vocal (Auto-Transcrit pour Sourds)
```json
{
  "type": "voice",
  "audio_url": "https://example.com/voice.mp3",
  "content": "Message vocal"
}
```
**→ Orchestrateur génère automatiquement transcription pour utilisateurs sourds**

#### 3. Question d'Étudiant
```json
{
  "type": "question",
  "content": "Comment calculer l'hypoténuse?",
  "subject": "mathematics",
  "priority": "normal"
}
```

#### 4. Réponse de Professeur
```json
{
  "type": "answer",
  "content": "L'hypoténuse se calcule avec a² + b² = c²",
  "question_id": "q_1234567890",
  "is_teacher": true
}
```

#### 5. Indicateur de Frappe
```json
{
  "type": "typing",
  "is_typing": true
}
```

### Fonctionnalités Accessibilité Intégrées

- ✅ **TTS Automatique**: Chaque message texte génère un fichier audio (`tts_audio_url`)
- ✅ **Transcriptions**: Messages vocaux transcrit automatiquement
- ✅ **Alertes Visuelles**: Remplacent notifications audio pour sourds
- ✅ **Alt Text**: Images avec descriptions pour screen readers
- ✅ **Vibrations**: Patterns tactiles sur mobile pour sourds

---

## 📊 Analytics & Monitoring

### Vue d'Ensemble Plateforme
```bash
GET http://localhost:8003/orchestrator/analytics/overview
```

**Retourne:**
- Métriques MedCare (consultations, prescriptions)
- Métriques IA2GOOD (volunteers, cases)
- Métriques EduVerify (learners, quizzes, chatrooms)
- Usage accessibilité (screen readers, captions, TTS)

### Rapport Accessibilité
```bash
GET http://localhost:8003/orchestrator/analytics/accessibility/report
```

**Retourne:**
- Nombre d'utilisateurs avec screen readers
- Requêtes captions/TTS
- Alertes visuelles délivrées
- Breakdown par module

---

## 🏗️ Architecture des Modules

### Module 1: MedCare AI (Port 8000)
**But:** Consultations médicales IA, prescriptions, suivi patients

**Endpoints Accessibilité:**
- `GET /medcare/prescription/{id}/tts` - Lecture audio prescriptions
- `GET /medcare/consultation/{id}/captions` - Captions vidéo consultations
- `POST /medcare/alert` - Alertes visuelles urgences médicales

### Module 2: IA2GOOD Volunteer (Port 8001) ✅ 100% Fonctionnel
**But:** Plateforme humanitaire, matching bénévoles, gestion cas

**Endpoints Accessibilité:**
- `GET /assignments/{id}/tts` - Instructions audio pour bénévoles aveugles
- `POST /cases/{id}/alert` - Alertes visuelles urgences humanitaires
- `WebSocket /ws/chat` - Chat avec accessibilité (déjà implémenté)

### Module 3: EduVerify (Port 8002) ✅ Nouveau Chatroom
**But:** Plateforme éducative, quiz IA, fact-checking, chatroom

**Endpoints Accessibilité:**
- `GET /eduverify/quiz/{id}/tts` - Lecture audio questions quiz
- `POST /eduverify/content/{id}/captions` - Captions vidéos éducatives
- `WebSocket /ws/chatroom` - Chat éducatif accessible (NOUVEAU ✨)
- `POST /eduverify/chatrooms/{id}/transcribe` - Transcription vocale temps réel

---

## 🔄 Orchestration & Communication

### Flow: Message Chatroom avec Accessibilité

```
1. Utilisateur envoie message via WebSocket
   ↓
2. EduVerify reçoit message
   ↓
3. EduVerify → Orchestrateur: "Génère TTS pour ce texte"
   ↓
4. Orchestrateur génère audio + captions
   ↓
5. EduVerify broadcast message enrichi:
   - content: "Texte original"
   - tts_audio_url: "/audio/tts_123.mp3" (pour aveugles)
   - transcription: "..." (pour sourds)
   - visual_indicator: {...} (alertes visuelles)
   ↓
6. Clients reçoivent message personnalisé selon préférences accessibilité
```

### Flow: Alerte Urgence Multi-Module

```
1. MedCare détecte urgence médicale
   ↓
2. MedCare → Orchestrateur: "Génère alerte visuelle urgente"
   ↓
3. Orchestrateur génère:
   - Visual alert (couleur rouge, flash, vibration)
   - TTS audio "Urgence médicale détectée"
   - Analytics tracking
   ↓
4. Orchestrateur → Tous modules concernés
   ↓
5. Modules broadcast aux utilisateurs avec personnalisation
```

---

## 🔮 Prochaines Étapes (Future Intégration)

### Phase 1: Intégration IACHERIE ⏳
- [ ] Connexion API Gateway IACHERIE
- [ ] Support 644+ langues/dialectes via IACHERIE
- [ ] Partage agents IA IACHERIE (53 agents)
- [ ] Orchestrateur comme proxy vers services IACHERIE

### Phase 2: Guardian Module ⏳
- [ ] Monitoring avancé des 3 modules
- [ ] Détection anomalies IA
- [ ] Alertes proactives
- [ ] Coût: En attente budget

---

## 📈 Tests & Validation

### Test Orchestrateur
```bash
# Health check
curl http://localhost:8003/orchestrator/health

# Liste fonctionnalités accessibilité
curl http://localhost:8003/orchestrator/accessibility/features

# Test TTS
curl -X POST http://localhost:8003/orchestrator/accessibility/tts \
  -H "Content-Type: application/json" \
  -d '{"text": "Test audio", "language": "fr"}'
```

### Test Chatroom EduVerify
```bash
# Créer une salle
curl -X POST http://localhost:8002/eduverify/chatrooms \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Mathématiques 101",
    "subject": "mathematics",
    "language": "fr",
    "accessibility_enabled": true
  }'

# WebSocket (utiliser outil WebSocket client)
wscat -c "ws://localhost:8002/ws/chatroom?room_id=test&user_id=user1&user_name=Alice&screen_reader=true"
```

---

## 🛠️ Dépannage

### Problème: Orchestrateur inaccessible
**Solution:** Vérifier qu'il tourne sur port 8003
```bash
netstat -tuln | grep 8003
```

### Problème: WebSocket chatroom échoue
**Solution:** Vérifier qu'EduVerify tourne et que orchestrateur est actif
```bash
curl http://localhost:8002/health
curl http://localhost:8003/orchestrator/health
```

### Problème: TTS/Captions ne fonctionnent pas
**Solution:** Les implémentations actuelles sont des mocks. Pour production:
1. Ajouter API keys (OpenAI Whisper, Google TTS, etc.)
2. Implémenter vraie génération audio/transcription
3. Voir TODO dans `accessibility_service.py`

---

## 📝 Notes Importantes

1. **Orchestrateur DOIT être démarré en premier** - Les autres modules s'y connectent
2. **Accessibilité est intégrée dès le départ** - Pas un ajout après coup
3. **Architecture prête pour IACHERIE** - Orchestrateur peut proxy vers IACHERIE
4. **Guardian module reporté** - Raison: coût élevé, future considération
5. **100% des endpoints Volunteer testés** - Base solide pour autres modules

---

## 👥 Contact & Support

**Développeur:** Fahed Mlaiel  
**Email:** mlaiel@live.de  
**Projet:** IA2GOOD - Plateforme humanitaire accessible universellement

---

**Version:** 1.0.0  
**Date:** 10 Octobre 2025  
**Status:** ✅ Orchestrateur opérationnel | ✅ Chatroom EduVerify prêt | ⏳ Intégration complète en cours
