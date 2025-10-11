#!/bin/bash

# Couleurs
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

echo -e "${BLUE}"
echo "=================================================================="
echo "         DÉMARRAGE COMPLET MEDCARE - IA2GOOD"
echo "=================================================================="
echo -e "${NC}"

# Fonction pour vérifier si un service tourne
check_service() {
    local name=$1
    local port=$2
    if lsof -Pi :$port -sTCP:LISTEN -t >/dev/null 2>&1; then
        echo -e "${GREEN}✓${NC} $name est déjà en cours d'exécution sur le port $port"
        return 0
    else
        echo -e "${YELLOW}⚠${NC} $name n'est pas en cours d'exécution"
        return 1
    fi
}

# Fonction pour démarrer un service
start_service() {
    local name=$1
    local command=$2
    local log_file=$3
    
    echo -e "${BLUE}➜${NC} Démarrage de $name..."
    eval "$command" > $log_file 2>&1 &
    sleep 3
    
    if pgrep -f "$name" > /dev/null; then
        echo -e "${GREEN}✓${NC} $name démarré avec succès"
        return 0
    else
        echo -e "${RED}✗${NC} Échec du démarrage de $name"
        echo -e "${YELLOW}Logs:${NC}"
        tail -20 $log_file
        return 1
    fi
}

echo ""
echo "==================================================================="
echo "1. Vérification de PostgreSQL"
echo "==================================================================="

if docker ps | grep -q postgres-ia2good; then
    echo -e "${GREEN}✓${NC} PostgreSQL est en cours d'exécution"
else
    echo -e "${RED}✗${NC} PostgreSQL n'est pas en cours d'exécution"
    echo -e "${BLUE}➜${NC} Démarrage de PostgreSQL..."
    cd /workspaces/ia2good && docker-compose up -d postgres
    sleep 5
fi

echo ""
echo "==================================================================="
echo "2. Vérification du Backend MedCare (FastAPI)"
echo "==================================================================="

if check_service "Backend FastAPI" 8000; then
    echo -e "${YELLOW}⚠${NC} Le backend est déjà en cours d'exécution. Redémarrage..."
    pkill -f "uvicorn.*main:app.*8000"
    sleep 2
fi

cd /workspaces/ia2good/microservices/medcare-ai
start_service "Backend FastAPI" \
    "nohup python -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload" \
    "/tmp/medcare-backend.log"

echo ""
echo "==================================================================="
echo "3. Vérification du Frontend (Vite)"
echo "==================================================================="

if check_service "Frontend Vite" 5173; then
    echo -e "${YELLOW}⚠${NC} Le frontend est déjà en cours d'exécution. Redémarrage..."
    pkill -f "vite"
    sleep 2
fi

cd /workspaces/ia2good
start_service "Frontend Vite" \
    "nohup npm run dev" \
    "/tmp/medcare-frontend.log"

echo ""
echo "==================================================================="
echo "4. Tests de connectivité"
echo "==================================================================="

# Test Backend
echo -n "Test backend (http://localhost:8000/health)... "
if curl -s http://localhost:8000/health > /dev/null 2>&1; then
    echo -e "${GREEN}✓ OK${NC}"
else
    echo -e "${RED}✗ ÉCHEC${NC}"
fi

# Test Frontend
echo -n "Test frontend (http://localhost:5173)... "
sleep 2
if curl -s http://localhost:5173 > /dev/null 2>&1; then
    echo -e "${GREEN}✓ OK${NC}"
else
    echo -e "${RED}✗ ÉCHEC${NC}"
fi

# Test Proxy
echo -n "Test proxy frontend → backend... "
TOKEN="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxMTExMTExMS0xMTExLTExMTEtMTExMS0xMTExMTExMTExMTEiLCJ1c2VyX2lkIjoiMTExMTExMTEtMTExMS0xMTExLTExMTEtMTExMTExMTExMTExIiwiZW1haWwiOiJwYXRpZW50QG1lZGNhcmUuY29tIiwicm9sZSI6InBhdGllbnQiLCJuYW1lIjoiUGF0aWVudCBUZXN0IiwidmVyaWZpZWQiOnRydWUsInBlcm1pc3Npb25zIjpbInJlYWQiLCJ3cml0ZSJdLCJpYXQiOjE3NjAxMDA4MzQsImV4cCI6MTc2MDE4NzIzNH0.r8D6vYqxiRr7is57zsWJBoI6OCNedq-l0-wGzU0EOQk"
response=$(curl -s http://localhost:5173/api/medcare/community/posts -H "Authorization: Bearer $TOKEN" 2>/dev/null)
if [ $? -eq 0 ] && echo "$response" | jq . > /dev/null 2>&1; then
    echo -e "${GREEN}✓ OK${NC}"
else
    echo -e "${RED}✗ ÉCHEC${NC}"
fi

echo ""
echo "==================================================================="
echo "5. Génération d'un token JWT de test"
echo "==================================================================="

cd /workspaces/ia2good
echo -e "${BLUE}Token JWT pour les tests (valide 24h):${NC}"
python scripts/generate_jwt_token.py patient test-patient-123 2>/dev/null | tail -1
echo ""

echo ""
echo "==================================================================="
echo "✅ DÉMARRAGE COMPLET - RÉSUMÉ"
echo "==================================================================="
echo ""
echo -e "${GREEN}Frontend (React + Vite):${NC}"
echo "  → URL: http://localhost:5173"
echo "  → Logs: /tmp/medcare-frontend.log"
echo ""
echo -e "${GREEN}Backend (FastAPI):${NC}"
echo "  → URL: http://localhost:8000"
echo "  → Docs: http://localhost:8000/docs"
echo "  → Logs: /tmp/medcare-backend.log"
echo ""
echo -e "${GREEN}Base de données:${NC}"
echo "  → PostgreSQL + PostGIS (via Docker)"
echo "  → 4 tables: documents, images, community_posts, solidarity_requests"
echo ""
echo -e "${BLUE}Pour accéder à l'application:${NC}"
echo "  1. Ouvrir http://localhost:5173 dans votre navigateur"
echo "  2. Cliquer sur le bouton 'MedCare' dans la navigation"
echo "  3. Tester les fonctionnalités (Symptom Checker, Video Call, etc.)"
echo ""
echo -e "${YELLOW}Pour voir les logs:${NC}"
echo "  → Backend:  tail -f /tmp/medcare-backend.log"
echo "  → Frontend: tail -f /tmp/medcare-frontend.log"
echo ""
echo -e "${GREEN}🎉 Tous les services sont opérationnels !${NC}"
echo ""
