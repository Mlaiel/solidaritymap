# 🚀 Accès Rapide à IA2Good dans GitHub Codespaces

## ✅ Le serveur est en cours d'exécution !

Le serveur Vite fonctionne sur le port **5173**.

---

## 🌐 Comment accéder à l'application

### ⚡ Méthode Rapide (Recommandé)

**Regardez en bas à droite de VS Code** - vous devriez voir une notification popup disant :

```
Your application running on port 5173 is available.
```

👉 **Cliquez simplement sur "Open in Browser"** dans cette notification !

---

### 📍 Méthode via l'onglet PORTS

1. **Ouvrez l'onglet PORTS** en bas de VS Code (à côté de Terminal, Problems, Output)
   
2. **Trouvez la ligne avec le port 5173** qui ressemble à :
   ```
   5173    Vite Frontend    https://opulent-disco-xxx.app.github.dev
   ```

3. **Cliquez sur l'icône du globe** 🌐 dans la colonne "Forwarded Address"

---

### 🔧 Si vous voyez l'erreur 502

L'erreur **HTTP ERROR 502** signifie que le port n'est pas correctement exposé. Voici comment corriger :

1. Dans l'onglet **PORTS**, faites un **clic droit** sur le port 5173

2. Sélectionnez **"Port Visibility"** → **"Public"**

3. Attendez 2-3 secondes

4. **Cliquez à nouveau sur l'icône du globe** 🌐

---

### 🎯 Méthode via la Palette de Commandes

1. Appuyez sur **Ctrl+Shift+P** (ou **Cmd+Shift+P** sur Mac)

2. Tapez : `Ports: Focus on Ports View`

3. Appuyez sur **Entrée**

4. Dans l'onglet PORTS qui s'ouvre, **clic droit sur 5173** → **"Open in Browser"**

---

## 🎨 Les 3 Interfaces Disponibles

Une fois l'application ouverte, vous verrez le **Module Selector** en haut :

### 1. ❤️ **IA2GOOD** (Interface originale)
- Gestion des cas humanitaires
- Dashboard bénévole
- Signalement de cas

### 2. 👥 **Volunteer** (Nouvelle interface)
- Navigation par cartes d'actions
- Voir les cas urgents
- Signaler un nouveau cas
- Mon impact et statistiques
- Annuaire des bénévoles

### 3. 🩺 **MedCare** (Nouvelle interface)
- Décrire les symptômes
- Analyser une image médicale
- Consultation vidéo urgente
- Historique des consultations
- Ordonnances

---

## 🐛 Dépannage

### Le serveur ne répond pas ?

Redémarrez le serveur :

```bash
# Dans le terminal VS Code
cd /workspaces/ia2good
npm run dev
```

### Utiliser le script de démarrage :

```bash
./start.sh
```

### Vérifier que le serveur fonctionne :

```bash
curl http://localhost:5173
```

Si vous voyez du HTML, le serveur fonctionne ! Le problème vient de l'exposition du port.

---

## 📝 Notes Techniques

- **Frontend**: Vite + React + TypeScript
- **Port**: 5173
- **Host**: 0.0.0.0 (accessible depuis l'extérieur)
- **Proxy API**: /api → http://localhost:8000

---

## ✅ Corrections Appliquées

Toutes les erreurs TypeScript ont été corrigées :
- ✅ `CommunicationInterface.tsx` - Types SpeechRecognition
- ✅ `calendar.tsx` - Components API
- ✅ `VolunteerMainDashboard.tsx` - Props complètes
- ✅ `MedCareDashboard.tsx` - Aucune erreur
- ✅ `App.tsx` - Intégration des 3 modules

---

## 📚 Documentation

- `INTERFACES_INTEGRATION.md` - Documentation complète des interfaces
- `WEBRTC_IMPLEMENTATION.md` - Implémentation WebRTC
- `FINAL_SUMMARY.md` - Résumé du projet

---

**🎉 L'application est prête à être testée !**

Si vous avez toujours l'erreur 502, c'est uniquement un problème de configuration GitHub Codespaces. Suivez les étapes "Si vous voyez l'erreur 502" ci-dessus.
