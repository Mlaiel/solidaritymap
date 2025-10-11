# EduVerify - Guide de Test Complet

## 🚀 Statut des Services

### Backend (Port 8002)
- **URL**: http://localhost:8002
- **Santé**: GET `/health`
- **Documentation**: http://localhost:8002/docs

### Frontend (Port 5173)
- **URL**: http://localhost:5173
- **Dashboard EduVerify**: Accessible depuis l'interface principale

### Base de Données
- **PostgreSQL**: localhost:5432
- **Database**: ia2good
- **User**: ia2good
- **Tables**: 9 tables eduverify_*

---

## 📋 Tests Backend - API Endpoints

### 1. Health Check
```bash
curl -s http://localhost:8002/health | jq '.'
```
**Résultat attendu:**
```json
{
  "status": "healthy",
  "service": "EduVerify",
  "version": "1.0.0"
}
```

### 2. Dashboard Analytics
```bash
curl -s http://localhost:8002/eduverify/analytics/dashboard | jq '.'
```
**Résultat attendu:**
```json
{
  "totalContent": 0,
  "quizzesGenerated": 0,
  "factChecksPerformed": 0,
  "activeChatrooms": 0,
  "languagesSupported": 100,
  "averageAccuracy": 92.5
}
```

### 3. Liste des Contenus
```bash
curl -s "http://localhost:8002/eduverify/content?page=1&per_page=10" | jq '.'
```

### 4. Upload de Contenu (Texte)
```bash
curl -X POST http://localhost:8002/eduverify/content/upload \
  -H "Content-Type: application/json" \
  -d '{
    "content_text": "Les mathématiques sont la science des nombres et des structures. L'\''algèbre étudie les relations entre les variables.",
    "content_type": "text",
    "title": "Introduction aux Mathématiques",
    "subject": "Mathématiques",
    "topic": "Algèbre de base",
    "language": "fr",
    "user_id": "00000000-0000-0000-0000-000000000001"
  }' | jq '.'
```
**Résultat attendu:** Retourne un ID de contenu

### 5. Génération de Quiz
```bash
# D'abord, récupérer un content_id du test précédent
CONTENT_ID="<ID_DU_CONTENU>"

curl -X POST http://localhost:8002/eduverify/quizzes/generate \
  -H "Content-Type: application/json" \
  -d "{
    \"content_id\": \"$CONTENT_ID\",
    \"title\": \"Quiz de Mathématiques\",
    \"difficulty\": \"medium\",
    \"total_questions\": 5,
    \"language\": \"fr\",
    \"user_id\": \"00000000-0000-0000-0000-000000000001\"
  }" | jq '.'
```
**Note:** Nécessite une clé API OpenAI configurée

### 6. Fact-Checking
```bash
curl -X POST http://localhost:8002/eduverify/fact-check/verify \
  -H "Content-Type: application/json" \
  -d '{
    "claim": "La Terre est ronde",
    "context": "",
    "language": "fr"
  }' | jq '.'
```
**Note:** Actuellement retourne des données mock

### 7. Liste des Chatrooms
```bash
curl -s http://localhost:8002/eduverify/chatrooms | jq '.'
```
**Résultat attendu:**
```json
{
  "items": [
    {
      "id": "general",
      "name": "Discussion Générale",
      "description": "Salle de discussion générale pour tous les sujets",
      "active_users": 0
    },
    ...
  ]
}
```

### 8. Analytics Stats
```bash
curl -s "http://localhost:8002/eduverify/analytics/stats?time_range=30days" | jq '.'
```

### 9. Analytics Subjects
```bash
curl -s "http://localhost:8002/eduverify/analytics/subjects?time_range=30days" | jq '.'
```

### 10. Analytics History
```bash
curl -s "http://localhost:8002/eduverify/analytics/history?limit=10" | jq '.'
```

---

## 🖥️ Tests Frontend - Interface Utilisateur

### 1. Accès au Dashboard
1. Ouvrir http://localhost:5173
2. Vérifier que le dashboard EduVerify s'affiche
3. Vérifier les statistiques du header (languages, accuracy)

### 2. Onglet "Upload"
**Tests à effectuer:**
- [ ] Cliquer sur l'onglet "Upload"
- [ ] Tester le mode "Fichier" avec drag & drop
- [ ] Tester le mode "Texte" en collant du texte
- [ ] Remplir les métadonnées (titre, sujet, topic, langue)
- [ ] Cliquer sur "Upload Content"
- [ ] Vérifier que le contenu est uploadé avec succès
- [ ] Noter l'ID du contenu retourné

**Résultat attendu:** 
- Barre de progression à 100%
- Message de succès avec ID du contenu
- Contenu sauvegardé dans PostgreSQL

### 3. Onglet "Quiz Generator"
**Tests à effectuer:**
- [ ] Cliquer sur l'onglet "Quiz"
- [ ] Sélectionner un contenu uploadé (dropdown)
- [ ] Entrer un titre de quiz
- [ ] Sélectionner la difficulté (Facile/Moyen/Difficile/Mixte)
- [ ] Ajuster le nombre de questions (slider 5-50)
- [ ] Définir le temps limite et score de passage
- [ ] Cliquer sur "Générer le Quiz avec IA"
- [ ] Attendre la génération (10-30 secondes)
- [ ] Vérifier la prévisualisation des questions

**Résultat attendu:**
- Questions générées avec options (QCM)
- Réponses correctes en vert
- Explications détaillées
- Possibilité de télécharger le quiz en JSON

**Note:** Nécessite `OPENAI_API_KEY` dans le backend

### 4. Onglet "Fact-Checking"
**Tests à effectuer:**
- [ ] Cliquer sur l'onglet "Fact Check"
- [ ] Entrer une déclaration à vérifier
- [ ] Cliquer sur "Vérifier avec IA"
- [ ] Vérifier le verdict (Vrai/Faux/Partiellement Vrai)
- [ ] Consulter le score de confiance
- [ ] Lire l'explication
- [ ] Consulter les sources avec liens
- [ ] Vérifier l'historique dans la sidebar

**Résultat attendu:**
- Verdict clair avec icône
- Score de confiance entre 0-100%
- Liste de sources avec crédibilité
- Historique des vérifications

### 5. Onglet "Chatroom"
**Tests à effectuer:**
- [ ] Cliquer sur l'onglet "Chatroom"
- [ ] Voir la liste des salles disponibles
- [ ] Cliquer sur une salle (ex: "Mathématiques")
- [ ] Vérifier la connexion WebSocket
- [ ] Activer les options d'accessibilité (TTS, captions, alertes visuelles)
- [ ] Envoyer un message
- [ ] Vérifier que le message apparaît
- [ ] Ouvrir un second navigateur et rejoindre la même salle
- [ ] Tester la communication entre deux utilisateurs

**Résultat attendu:**
- Connexion WebSocket établie
- Messages envoyés et reçus en temps réel
- TTS fonctionne sur les messages reçus
- Badge "Connecté" visible

### 6. Onglet "Analytics"
**Tests à effectuer:**
- [ ] Cliquer sur l'onglet "Analytics"
- [ ] Voir les 4 cartes de statistiques
- [ ] Changer le filtre de temps (7/30/90 jours, tout)
- [ ] Consulter "Performance par Matière"
- [ ] Consulter "Historique des Quiz"
- [ ] Vérifier la série en cours (si applicable)
- [ ] Cliquer sur le bouton d'export

**Résultat attendu:**
- Statistiques affichées correctement
- Graphiques de progression
- Liste des quiz complétés
- Export JSON téléchargeable

---

## 🗄️ Tests Base de Données

### Vérifier les tables créées
```bash
docker exec ia2good-postgres psql -U ia2good -d ia2good -c "\dt eduverify_*"
```

### Compter les contenus
```bash
docker exec ia2good-postgres psql -U ia2good -d ia2good -c "SELECT COUNT(*) FROM eduverify_content;"
```

### Compter les quiz
```bash
docker exec ia2good-postgres psql -U ia2good -d ia2good -c "SELECT COUNT(*) FROM eduverify_quizzes;"
```

### Voir le dernier contenu uploadé
```bash
docker exec ia2good-postgres psql -U ia2good -d ia2good -c "SELECT id, title, subject, content_type, created_at FROM eduverify_content ORDER BY created_at DESC LIMIT 1;"
```

### Voir les questions d'un quiz
```bash
docker exec ia2good-postgres psql -U ia2good -d ia2good -c "SELECT question_text, question_type, difficulty FROM eduverify_questions LIMIT 5;"
```

---

## 🐛 Diagnostic des Erreurs

### Erreur HTTP 500
**Causes possibles:**
1. Problème de connexion PostgreSQL
2. Erreur SQLAlchemy (relationships)
3. Clé API manquante (OpenAI)
4. CORS non configuré

**Commandes de diagnostic:**
```bash
# Vérifier les logs backend
tail -50 /tmp/eduverify.log

# Vérifier le processus backend
lsof -i :8002

# Tester la connexion PostgreSQL
docker exec ia2good-postgres psql -U ia2good -d ia2good -c "SELECT 1;"

# Redémarrer le backend
lsof -ti:8002 | xargs kill -9 2>/dev/null
cd /workspaces/ia2good/microservices/eduverify
python -m uvicorn main:app --host 0.0.0.0 --port 8002 --reload > /tmp/eduverify.log 2>&1 &
```

### Erreur de CORS
**Vérifier que le CORS est configuré dans main.py:**
```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

### Erreur TypeScript (Frontend)
**Les erreurs d'import des panels sont normales (cache TypeScript)**

Le frontend compile et fonctionne malgré les warnings.

---

## ✅ Checklist de Validation Complète

### Backend
- [ ] Health check répond 200 OK
- [ ] Upload de contenu fonctionne et retourne un ID
- [ ] Quiz generation démarre (même avec mock si pas d'API key)
- [ ] Fact-checking retourne un verdict
- [ ] Chatrooms WebSocket accepte les connexions
- [ ] Analytics endpoints retournent des données

### Frontend
- [ ] Dashboard s'affiche correctement
- [ ] Upload panel accepte du texte/fichiers
- [ ] Quiz generator affiche la prévisualisation
- [ ] Fact-checking affiche le verdict et sources
- [ ] Chatroom se connecte et envoie des messages
- [ ] Analytics affiche les graphiques

### Base de Données
- [ ] 9 tables eduverify_* existent
- [ ] ContentModel sauvegarde correctement
- [ ] QuizModel et QuestionModel créent des enregistrements
- [ ] Relationships fonctionnent sans erreur

### Intégration
- [ ] Frontend communique avec backend (pas d'erreur CORS)
- [ ] Upload → Quiz génération → Prévisualisation fonctionne end-to-end
- [ ] WebSocket chatroom fonctionne entre deux clients
- [ ] Données persistent en base de données

---

## 🎯 Prochaines Améliorations

1. **Fact-Checking Backend Réel**
   - Intégrer Google Search API
   - Analyser avec LLM (GPT-4)
   - Calculer score de confiance réel

2. **Quiz Submission**
   - Endpoint pour soumettre les réponses d'un quiz
   - Calcul du score automatique
   - Sauvegarde dans QuizSubmissionModel

3. **User Progress Tracking**
   - Suivre le temps passé sur chaque contenu
   - Calculer la progression par sujet
   - Générer des recommandations personnalisées

4. **Chatroom Persistance**
   - Sauvegarder l'historique des messages
   - Récupérer l'historique au chargement
   - Support des pièces jointes

5. **Analytics Avancées**
   - Graphiques avec Chart.js/Recharts
   - Filtres de date interactifs
   - Export en CSV/PDF

---

## 📞 Support

En cas de problème:
1. Vérifier les logs: `tail -50 /tmp/eduverify.log`
2. Redémarrer les services (voir section Diagnostic)
3. Vérifier la connexion PostgreSQL
4. Consulter la documentation: http://localhost:8002/docs
