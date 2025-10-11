#!/bin/bash

# Script de test complet de l'intégration frontend-backend MedCare

TOKEN="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxMTExMTExMS0xMTExLTExMTEtMTExMS0xMTExMTExMTExMTEiLCJ1c2VyX2lkIjoiMTExMTExMTEtMTExMS0xMTExLTExMTEtMTExMTExMTExMTExIiwiZW1haWwiOiJwYXRpZW50QG1lZGNhcmUuY29tIiwicm9sZSI6InBhdGllbnQiLCJuYW1lIjoiUGF0aWVudCBUZXN0IiwidmVyaWZpZWQiOnRydWUsInBlcm1pc3Npb25zIjpbInJlYWQiLCJ3cml0ZSJdLCJpYXQiOjE3NjAxMDA4MzQsImV4cCI6MTc2MDE4NzIzNH0.r8D6vYqxiRr7is57zsWJBoI6OCNedq-l0-wGzU0EOQk"

GREEN='\033[0;32m'
RED='\033[0;31m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m'

echo -e "${BLUE}"
echo "=================================================================="
echo "       TEST COMPLET - INTÉGRATION MEDCARE"
echo "=================================================================="
echo -e "${NC}"

PASSED=0
FAILED=0
TOTAL=0

test_endpoint() {
    local name="$1"
    local method="$2"
    local url="$3"
    local data="$4"
    local expected_field="$5"
    
    TOTAL=$((TOTAL + 1))
    echo -n "[$TOTAL] $name... "
    
    if [ "$method" = "POST" ]; then
        response=$(curl -s "$url" -X POST \
            -H "Content-Type: application/json" \
            -H "Authorization: Bearer $TOKEN" \
            -d "$data" 2>/dev/null)
    else
        response=$(curl -s "$url" \
            -H "Authorization: Bearer $TOKEN" 2>/dev/null)
    fi
    
    if echo "$response" | jq -e ".$expected_field" > /dev/null 2>&1; then
        echo -e "${GREEN}✓ PASSED${NC}"
        PASSED=$((PASSED + 1))
        return 0
    elif echo "$response" | jq -e "type" | grep -q "array" 2>/dev/null; then
        echo -e "${GREEN}✓ PASSED${NC} (array response)"
        PASSED=$((PASSED + 1))
        return 0
    else
        echo -e "${RED}✗ FAILED${NC}"
        FAILED=$((FAILED + 1))
        echo "   Response: $(echo $response | jq . 2>/dev/null || echo $response)"
        return 1
    fi
}

echo ""
echo "==================================================================="
echo "VIA PROXY VITE (Frontend → Backend)"
echo "==================================================================="
echo ""

# Symptoms
test_endpoint "Symptom Report (Proxy)" "POST" \
    "http://localhost:5173/api/medcare/symptoms/report" \
    '{"patient_id":"11111111-1111-1111-1111-111111111111","symptoms":{"fever":{"severity":8}},"severity":7,"duration_hours":48,"body_parts":["chest"],"images":[]}' \
    "id"

# Consultations
test_endpoint "Consultation History (Proxy)" "GET" \
    "http://localhost:5173/api/medcare/consultations/patient/11111111-1111-1111-1111-111111111111" \
    "" \
    "type"

# Prescriptions
test_endpoint "Prescriptions List (Proxy)" "GET" \
    "http://localhost:5173/api/medcare/prescriptions/patient/11111111-1111-1111-1111-111111111111" \
    "" \
    "type"

# Community
test_endpoint "Community Posts (Proxy)" "GET" \
    "http://localhost:5173/api/medcare/community/posts" \
    "" \
    "type"

# WebRTC
test_endpoint "WebRTC Peers (Proxy)" "GET" \
    "http://localhost:5173/api/medcare/webrtc/peers/test-room-123" \
    "" \
    "room_id"

echo ""
echo "==================================================================="
echo "ACCÈS DIRECT AU BACKEND (Sans proxy)"
echo "==================================================================="
echo ""

# Direct backend tests
test_endpoint "Symptom Report (Direct)" "POST" \
    "http://localhost:8000/medcare/symptoms/report" \
    '{"patient_id":"11111111-1111-1111-1111-111111111111","symptoms":{"cough":{"severity":6}},"severity":6,"duration_hours":24,"body_parts":["throat"],"images":[]}' \
    "id"

test_endpoint "Community Trending (Direct)" "GET" \
    "http://localhost:8000/medcare/community/trending" \
    "" \
    "type"

test_endpoint "Solidarity Requests (Direct)" "GET" \
    "http://localhost:8000/medcare/solidarity/requests" \
    "" \
    "type"

echo ""
echo "==================================================================="
echo "RÉSUMÉ DES TESTS"
echo "==================================================================="
echo ""
echo -e "Total: $TOTAL"
echo -e "Réussis: ${GREEN}$PASSED${NC}"
echo -e "Échoués: ${RED}$FAILED${NC}"
echo ""

if [ $FAILED -eq 0 ]; then
    echo -e "${GREEN}🎉 TOUS LES TESTS SONT PASSÉS !${NC}"
    echo ""
    echo -e "${BLUE}L'intégration frontend-backend est 100% opérationnelle.${NC}"
    echo ""
    echo "Vous pouvez maintenant :"
    echo "  → Ouvrir http://localhost:5173 dans votre navigateur"
    echo "  → Cliquer sur 'MedCare' pour accéder au dashboard"
    echo "  → Tester les fonctionnalités en temps réel"
    echo ""
    exit 0
else
    echo -e "${YELLOW}⚠ Certains tests ont échoué${NC}"
    echo ""
    echo "Vérifier :"
    echo "  → Backend sur port 8000: ps aux | grep uvicorn"
    echo "  → Frontend sur port 5173: ps aux | grep vite"
    echo "  → Logs backend: tail -f /tmp/medcare-backend.log"
    echo "  → Logs frontend: tail -f /tmp/medcare-frontend.log"
    echo ""
    exit 1
fi
