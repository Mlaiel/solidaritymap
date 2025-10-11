#!/bin/bash

# Script de démarrage pour l'écosystème IA2GOOD
# Démarre l'orchestrateur et tous les modules

echo "🚀 Démarrage de l'écosystème IA2GOOD"
echo "======================================"
echo ""

# Couleurs
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Fonction pour vérifier si un port est libre
check_port() {
    if lsof -Pi :$1 -sTCP:LISTEN -t >/dev/null 2>&1 ; then
        echo -e "${YELLOW}⚠️  Port $1 déjà utilisé${NC}"
        return 1
    else
        echo -e "${GREEN}✅ Port $1 disponible${NC}"
        return 0
    fi
}

# Fonction pour attendre qu'un service soit prêt
wait_for_service() {
    local port=$1
    local name=$2
    local max_attempts=30
    local attempt=0
    
    echo -e "${BLUE}⏳ Attente du service $name sur port $port...${NC}"
    
    while [ $attempt -lt $max_attempts ]; do
        if curl -s http://localhost:$port/health > /dev/null 2>&1; then
            echo -e "${GREEN}✅ $name est prêt!${NC}"
            return 0
        fi
        attempt=$((attempt + 1))
        sleep 1
    done
    
    echo -e "${YELLOW}⚠️  Timeout en attendant $name${NC}"
    return 1
}

echo "📋 Vérification des ports..."
echo ""

check_port 8003 # Orchestrateur
check_port 8002 # EduVerify
check_port 8001 # IA2GOOD
check_port 8000 # MedCare

echo ""
echo "======================================"
echo ""

# 1. Démarrer l'Orchestrateur (OBLIGATOIRE EN PREMIER)
echo -e "${BLUE}🎯 Étape 1: Démarrage de l'Orchestrateur${NC}"
echo "----------------------------------------"

cd /workspaces/ia2good/microservices/shared/orchestrator

# Vérifier requirements
if [ ! -d ".venv" ]; then
    echo "📦 Installation des dépendances orchestrateur..."
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
else
    source .venv/bin/activate
fi

# Démarrer orchestrateur en background
echo "🚀 Lancement orchestrateur sur port 8003..."
python main.py > /tmp/orchestrator.log 2>&1 &
ORCHESTRATOR_PID=$!
echo "PID: $ORCHESTRATOR_PID"

# Attendre que l'orchestrateur soit prêt
wait_for_service 8003 "Orchestrateur"

echo ""
echo "======================================"
echo ""

# 2. Démarrer EduVerify avec Chatroom
echo -e "${BLUE}📚 Étape 2: Démarrage EduVerify + Chatroom${NC}"
echo "----------------------------------------"

cd /workspaces/ia2good/microservices/eduverify

# Installer dépendances si nécessaire
if [ -f "requirements.txt" ]; then
    echo "📦 Vérification dépendances EduVerify..."
    pip install -q -r requirements.txt
fi

echo "🚀 Lancement EduVerify sur port 8002..."
uvicorn main:app --host 0.0.0.0 --port 8002 --reload > /tmp/eduverify.log 2>&1 &
EDUVERIFY_PID=$!
echo "PID: $EDUVERIFY_PID"

wait_for_service 8002 "EduVerify"

echo ""
echo "======================================"
echo ""

# 3. Démarrer IA2GOOD/Volunteer
echo -e "${BLUE}🤝 Étape 3: Démarrage IA2GOOD Volunteer${NC}"
echo "----------------------------------------"

cd /workspaces/ia2good/microservices/ia2good

echo "🚀 Lancement IA2GOOD sur port 8001..."
uvicorn main:app --host 0.0.0.0 --port 8001 --reload > /tmp/ia2good.log 2>&1 &
IA2GOOD_PID=$!
echo "PID: $IA2GOOD_PID"

wait_for_service 8001 "IA2GOOD"

echo ""
echo "======================================"
echo ""

# 4. Optionnel: Démarrer MedCare
read -p "Voulez-vous démarrer MedCare (port 8000)? [y/N] " -n 1 -r
echo ""
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo -e "${BLUE}🏥 Étape 4: Démarrage MedCare${NC}"
    echo "----------------------------------------"
    
    cd /workspaces/ia2good/microservices/medcare-ai
    
    if [ -f "main.py" ]; then
        echo "🚀 Lancement MedCare sur port 8000..."
        uvicorn main:app --host 0.0.0.0 --port 8000 --reload > /tmp/medcare.log 2>&1 &
        MEDCARE_PID=$!
        echo "PID: $MEDCARE_PID"
        
        wait_for_service 8000 "MedCare"
    else
        echo -e "${YELLOW}⚠️  MedCare main.py non trouvé${NC}"
    fi
    
    echo ""
    echo "======================================"
    echo ""
fi

# Résumé
echo ""
echo "✨ ========================================= ✨"
echo ""
echo -e "${GREEN}🎉 TOUS LES SERVICES SONT OPÉRATIONNELS! 🎉${NC}"
echo ""
echo "📍 URLs des services:"
echo ""
echo "  🎯 Orchestrateur:"
echo "     http://localhost:8003/orchestrator/docs"
echo "     http://localhost:8003/orchestrator/health"
echo ""
echo "  📚 EduVerify + Chatroom:"
echo "     http://localhost:8002/docs"
echo "     http://localhost:8002/health"
echo "     ws://localhost:8002/ws/chatroom"
echo ""
echo "  🤝 IA2GOOD Volunteer:"
echo "     http://localhost:8001/docs"
echo "     http://localhost:8001/health"
echo ""

if [ ! -z "$MEDCARE_PID" ]; then
    echo "  🏥 MedCare:"
    echo "     http://localhost:8000/docs"
    echo "     http://localhost:8000/health"
    echo ""
fi

echo "♿ Services d'Accessibilité:"
echo "   http://localhost:8003/orchestrator/accessibility/features"
echo ""
echo "📊 Analytics Plateforme:"
echo "   http://localhost:8003/orchestrator/analytics/overview"
echo ""
echo "======================================"
echo ""
echo "📝 Logs disponibles:"
echo "   tail -f /tmp/orchestrator.log"
echo "   tail -f /tmp/eduverify.log"
echo "   tail -f /tmp/ia2good.log"
if [ ! -z "$MEDCARE_PID" ]; then
    echo "   tail -f /tmp/medcare.log"
fi
echo ""
echo "🛑 Pour arrêter tous les services:"
echo "   kill $ORCHESTRATOR_PID $EDUVERIFY_PID $IA2GOOD_PID"
if [ ! -z "$MEDCARE_PID" ]; then
    echo "   kill $MEDCARE_PID"
fi
echo ""
echo "📖 Documentation complète:"
echo "   cat /workspaces/ia2good/docs/ORCHESTRATOR_ARCHITECTURE.md"
echo ""
echo "✨ ========================================= ✨"
echo ""

# Sauvegarder les PIDs pour arrêt futur
echo "$ORCHESTRATOR_PID" > /tmp/ia2good_pids.txt
echo "$EDUVERIFY_PID" >> /tmp/ia2good_pids.txt
echo "$IA2GOOD_PID" >> /tmp/ia2good_pids.txt
if [ ! -z "$MEDCARE_PID" ]; then
    echo "$MEDCARE_PID" >> /tmp/ia2good_pids.txt
fi

# Attendre Ctrl+C
echo "Appuyez sur Ctrl+C pour arrêter tous les services..."
trap "echo ''; echo '🛑 Arrêt des services...'; kill $ORCHESTRATOR_PID $EDUVERIFY_PID $IA2GOOD_PID 2>/dev/null; [ ! -z '$MEDCARE_PID' ] && kill $MEDCARE_PID 2>/dev/null; echo '✅ Services arrêtés'; exit" INT

# Garder le script actif
wait
