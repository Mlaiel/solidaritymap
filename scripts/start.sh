#!/bin/bash

echo "🚀 Démarrage de IA2Good..."
echo ""

# Tuer les anciens processus
pkill -f vite 2>/dev/null

# Attendre un peu
sleep 1

# Démarrer Vite
echo "📦 Démarrage du serveur Vite..."
cd /workspaces/ia2good
npm run dev &

# Attendre que le serveur démarre
echo "⏳ Attente du démarrage du serveur..."
sleep 5

echo ""
echo "✅ Serveur démarré !"
echo ""
echo "🌐 Pour accéder à l'application:"
echo ""
echo "📍 MÉTHODE 1 (Recommandé):"
echo "   1. Regardez en bas de VS Code, vous devriez voir une notification"
echo "   2. Cliquez sur 'Open in Browser' dans la notification"
echo ""
echo "📍 MÉTHODE 2:"
echo "   1. Cliquez sur l'onglet 'PORTS' en bas de VS Code"
echo "   2. Trouvez le port 5173"
echo "   3. Cliquez sur l'icône du globe 🌐 dans la colonne 'Forwarded Address'"
echo ""
echo "📍 MÉTHODE 3:"
echo "   1. Appuyez sur Ctrl+Shift+P (ou Cmd+Shift+P sur Mac)"
echo "   2. Tapez: 'Ports: Focus on Ports View'"
echo "   3. Faites un clic droit sur le port 5173"
echo "   4. Sélectionnez 'Open in Browser'"
echo ""
echo "🔧 Si l'erreur 502 persiste:"
echo "   1. Dans l'onglet PORTS, faites un clic droit sur le port 5173"
echo "   2. Sélectionnez 'Port Visibility' → 'Public'"
echo "   3. Réessayez d'ouvrir le navigateur"
echo ""
echo "✨ Les interfaces sont prêtes:"
echo "   - IA2GOOD: Interface originale avec gestion des cas"
echo "   - Volunteer: Nouvelle interface bénévole avec navigation intuitive"
echo "   - MedCare: Nouvelle interface médicale avec consultations"
echo ""

# Garder le script en cours d'exécution
wait
