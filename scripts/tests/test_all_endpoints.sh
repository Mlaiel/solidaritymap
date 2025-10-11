#!/bin/bash
# Script de test complet - Tous les endpoints IA2GOOD

echo "🧪 TESTS COMPLETS IA2GOOD ECOSYSTEM"
echo "======================================"
echo ""

# Couleurs
GREEN='\033[0;32m'
RED='\033[0;31m'
BLUE='\033[0;34m'
NC='\033[0m'

PASSED=0
FAILED=0

test_endpoint() {
    local name="$1"
    local url="$2"
    local method="${3:-GET}"
    local data="$4"
    
    echo -n "Testing: $name ... "
    
    if [ "$method" = "POST" ]; then
        response=$(curl -s -X POST "$url" -H "Content-Type: application/json" -d "$data" -w "\n%{http_code}")
    else
        response=$(curl -s -X "$method" "$url" -w "\n%{http_code}")
    fi
    
    http_code=$(echo "$response" | tail -n 1)
    body=$(echo "$response" | head -n -1)
    
    if [ "$http_code" -ge 200 ] && [ "$http_code" -lt 300 ]; then
        echo -e "${GREEN}✅ PASS${NC} (HTTP $http_code)"
        PASSED=$((PASSED + 1))
        return 0
    else
        echo -e "${RED}❌ FAIL${NC} (HTTP $http_code)"
        echo "   Response: $body"
        FAILED=$((FAILED + 1))
        return 1
    fi
}

echo -e "${BLUE}═══ ORCHESTRATEUR (Port 8003) ═══${NC}"
echo ""

test_endpoint "Root" "http://localhost:8003/"
test_endpoint "Health Check" "http://localhost:8003/orchestrator/health"
test_endpoint "Status" "http://localhost:8003/orchestrator/status"
test_endpoint "Analytics Overview" "http://localhost:8003/orchestrator/analytics/overview"
test_endpoint "Accessibility Features" "http://localhost:8003/orchestrator/accessibility/features"
test_endpoint "TTS" "http://localhost:8003/orchestrator/accessibility/tts" "POST" '{"text":"Test","language":"fr"}'
test_endpoint "Visual Alert" "http://localhost:8003/orchestrator/accessibility/visual-alert" "POST" '{"alert_type":"info","message":"Test","priority":"normal"}'

echo ""
echo -e "${BLUE}═══ EDUVERIFY + CHATROOM (Port 8002) ═══${NC}"
echo ""

test_endpoint "Root" "http://localhost:8002/"
test_endpoint "Health" "http://localhost:8002/health"
test_endpoint "Create Chatroom" "http://localhost:8002/chatrooms" "POST" '{"name":"Test","subject":"math","language":"fr"}'

# Récupérer l'ID de la room créée
ROOM_RESPONSE=$(curl -s -X POST "http://localhost:8002/chatrooms" -H "Content-Type: application/json" -d '{"name":"TestRoom","subject":"test","language":"fr"}')
ROOM_ID=$(echo "$ROOM_RESPONSE" | jq -r '.id')

if [ "$ROOM_ID" != "null" ] && [ ! -z "$ROOM_ID" ]; then
    test_endpoint "Get Participants" "http://localhost:8002/chatrooms/$ROOM_ID/participants"
    test_endpoint "Get Messages" "http://localhost:8002/chatrooms/$ROOM_ID/messages"
fi

test_endpoint "Content Upload (Mock)" "http://localhost:8002/eduverify/content?title=Test&content_type=text&text=TestContent" "POST"

echo ""
echo -e "${BLUE}═══ IA2GOOD VOLUNTEER (Port 8001) ═══${NC}"
echo ""

test_endpoint "Root" "http://localhost:8001/"
test_endpoint "Health" "http://localhost:8001/health"

echo ""
echo "======================================"
echo -e "${GREEN}PASSED: $PASSED${NC}"
echo -e "${RED}FAILED: $FAILED${NC}"
echo ""

if [ $FAILED -eq 0 ]; then
    echo -e "${GREEN}🎉 ALL TESTS PASSED!${NC}"
    exit 0
else
    echo -e "${RED}⚠️  SOME TESTS FAILED${NC}"
    exit 1
fi
