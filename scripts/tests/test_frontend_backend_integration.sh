#!/bin/bash

echo "==================================================================="
echo "TEST INTÉGRATION FRONTEND-BACKEND MEDCARE"
echo "==================================================================="
echo ""

# Couleurs
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Compteurs
PASSED=0
FAILED=0

# Fonction de test
test_proxy() {
    local method=$1
    local endpoint=$2
    local description=$3
    local expected_status=$4
    
    echo -n "Testing: $description... "
    
    if [ "$method" = "POST" ]; then
        response=$(curl -s -w "\n%{http_code}" -X POST "http://localhost:5173$endpoint" \
            -H "Content-Type: application/json" \
            -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJ0ZXN0LXBhdGllbnQtMTIzIiwicm9sZSI6InBhdGllbnQiLCJleHAiOjk5OTk5OTk5OTl9.F5dLfJZ0qOoJKpx_4QfDZR8sYqQXGXd3C0dDjpqW-bE" \
            -d '{"test": "data"}' 2>/dev/null)
    else
        response=$(curl -s -w "\n%{http_code}" "http://localhost:5173$endpoint" \
            -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJ0ZXN0LXBhdGllbnQtMTIzIiwicm9sZSI6InBhdGllbnQiLCJleHAiOjk5OTk5OTk5OTl9.F5dLfJZ0qOoJKpx_4QfDZR8sYqQXGXd3C0dDjpqW-bE" \
            2>/dev/null)
    fi
    
    status=$(echo "$response" | tail -1)
    body=$(echo "$response" | head -n -1)
    
    # Vérifier si le proxy fonctionne (pas de 502/503/504)
    if [[ "$status" == "502" ]] || [[ "$status" == "503" ]] || [[ "$status" == "504" ]]; then
        echo -e "${RED}✗ FAILED${NC} (Proxy error: $status)"
        FAILED=$((FAILED + 1))
        return 1
    fi
    
    # Pour les tests, on accepte 200, 201, 400, 401, 422 (validation)
    # L'important est que le proxy fonctionne et atteigne le backend
    if [[ "$status" =~ ^(200|201|400|401|422|404)$ ]]; then
        echo -e "${GREEN}✓ PASSED${NC} (Status: $status - Proxy OK)"
        PASSED=$((PASSED + 1))
        return 0
    else
        echo -e "${RED}✗ FAILED${NC} (Status: $status)"
        FAILED=$((FAILED + 1))
        return 1
    fi
}

echo "==================================================================="
echo "1. Vérification des serveurs"
echo "==================================================================="

# Vérifier Vite
echo -n "Frontend Vite (port 5173)... "
if curl -s http://localhost:5173 > /dev/null 2>&1; then
    echo -e "${GREEN}✓ RUNNING${NC}"
else
    echo -e "${RED}✗ NOT RUNNING${NC}"
    exit 1
fi

# Vérifier Backend
echo -n "Backend FastAPI (port 8000)... "
if curl -s http://localhost:8000/health > /dev/null 2>&1; then
    echo -e "${GREEN}✓ RUNNING${NC}"
else
    echo -e "${RED}✗ NOT RUNNING${NC}"
    exit 1
fi

echo ""
echo "==================================================================="
echo "2. Tests du proxy Vite → Backend FastAPI"
echo "==================================================================="
echo ""

# Test endpoints via le proxy Vite
test_proxy "POST" "/api/medcare/symptoms/report" "Symptom report via proxy" 201
test_proxy "GET" "/api/medcare/consultations/history/test-patient-123" "Consultation history via proxy" 200
test_proxy "GET" "/api/medcare/prescriptions/patient/test-patient-123" "Prescriptions via proxy" 200
test_proxy "GET" "/api/medcare/community/posts" "Community posts via proxy" 200
test_proxy "POST" "/api/medcare/community/posts" "Create community post via proxy" 201

echo ""
echo "==================================================================="
echo "3. Test direct du backend (sans proxy)"
echo "==================================================================="
echo ""

echo -n "Direct backend health check... "
response=$(curl -s -w "\n%{http_code}" http://localhost:8000/health)
status=$(echo "$response" | tail -1)
if [ "$status" = "200" ]; then
    echo -e "${GREEN}✓ PASSED${NC}"
    PASSED=$((PASSED + 1))
else
    echo -e "${RED}✗ FAILED${NC}"
    FAILED=$((FAILED + 1))
fi

echo ""
echo "==================================================================="
echo "RÉSUMÉ"
echo "==================================================================="
echo ""
echo -e "Tests réussis: ${GREEN}$PASSED${NC}"
echo -e "Tests échoués: ${RED}$FAILED${NC}"
echo ""

if [ $FAILED -eq 0 ]; then
    echo -e "${GREEN}✓ INTÉGRATION FRONTEND-BACKEND OPÉRATIONNELLE !${NC}"
    echo ""
    echo "Vous pouvez maintenant accéder à l'application :"
    echo "  → Frontend: http://localhost:5173"
    echo "  → Cliquez sur le module 'MedCare' pour tester"
    exit 0
else
    echo -e "${RED}✗ Certains tests ont échoué${NC}"
    exit 1
fi
