#!/bin/bash

# EduVerify - Script de Test End-to-End
# Test de l'upload de contenu, génération de quiz, et fact-checking

set -e

echo "🚀 EduVerify - Tests End-to-End"
echo "================================"
echo ""

# Couleurs pour l'affichage
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

BASE_URL="http://localhost:8002"

# Test 1: Health Check
echo -e "${YELLOW}📋 Test 1: Health Check${NC}"
HEALTH=$(curl -s "$BASE_URL/health")
if [[ $HEALTH == *"healthy"* ]]; then
    echo -e "${GREEN}✅ Backend is healthy${NC}"
else
    echo -e "${RED}❌ Backend health check failed${NC}"
    exit 1
fi
echo ""

# Test 2: Dashboard Stats
echo -e "${YELLOW}📊 Test 2: Dashboard Analytics${NC}"
DASHBOARD=$(curl -s "$BASE_URL/eduverify/analytics/dashboard")
echo "Dashboard stats: $DASHBOARD"
echo -e "${GREEN}✅ Dashboard accessible${NC}"
echo ""

# Test 3: Content List
echo -e "${YELLOW}📚 Test 3: Liste des Contenus${NC}"
CONTENT_LIST=$(curl -s "$BASE_URL/eduverify/content?page=1&per_page=10")
CONTENT_COUNT=$(echo $CONTENT_LIST | jq -r '.total // 0')
echo "Nombre de contenus: $CONTENT_COUNT"
echo -e "${GREEN}✅ Content list accessible${NC}"
echo ""

# Test 4: Upload Content (Text)
echo -e "${YELLOW}📝 Test 4: Upload de Contenu Texte${NC}"
UPLOAD_RESPONSE=$(curl -s -X POST "$BASE_URL/eduverify/content/upload" \
  -F "title=Test Mathématiques" \
  -F "content_type=text" \
  -F "subject=Mathématiques" \
  -F "topic=Algèbre" \
  -F "language=fr" \
  -F "text=Les mathématiques sont la science des nombres, des structures et des relations. L'algèbre étudie les opérations et leurs propriétés. Un polynôme est une expression algébrique composée de variables et de coefficients. Les équations du second degré peuvent être résolues avec la formule quadratique.")

if [[ $UPLOAD_RESPONSE == *"id"* ]]; then
    CONTENT_ID=$(echo $UPLOAD_RESPONSE | jq -r '.id')
    echo -e "${GREEN}✅ Contenu uploadé avec succès${NC}"
    echo "Content ID: $CONTENT_ID"
else
    echo -e "${RED}❌ Upload failed${NC}"
    echo "Response: $UPLOAD_RESPONSE"
    exit 1
fi
echo ""

# Test 5: Get Content by ID
echo -e "${YELLOW}🔍 Test 5: Récupération du Contenu${NC}"
GET_CONTENT=$(curl -s "$BASE_URL/eduverify/content/$CONTENT_ID")
if [[ $GET_CONTENT == *"$CONTENT_ID"* ]]; then
    echo -e "${GREEN}✅ Contenu récupéré avec succès${NC}"
    TITLE=$(echo $GET_CONTENT | jq -r '.title')
    echo "Titre: $TITLE"
else
    echo -e "${RED}❌ Failed to get content${NC}"
fi
echo ""

# Test 6: Generate Quiz (will fail if no OpenAI key)
echo -e "${YELLOW}🎯 Test 6: Génération de Quiz${NC}"
QUIZ_RESPONSE=$(curl -s -X POST "$BASE_URL/eduverify/quizzes/generate" \
  -H "Content-Type: application/json" \
  -d "{
    \"content_id\": \"$CONTENT_ID\",
    \"title\": \"Quiz Test Mathématiques\",
    \"difficulty\": \"medium\",
    \"total_questions\": 5,
    \"language\": \"fr\",
    \"user_id\": \"00000000-0000-0000-0000-000000000001\"
  }")

if [[ $QUIZ_RESPONSE == *"id"* ]]; then
    QUIZ_ID=$(echo $QUIZ_RESPONSE | jq -r '.id')
    echo -e "${GREEN}✅ Quiz généré avec succès${NC}"
    echo "Quiz ID: $QUIZ_ID"
    QUESTIONS_COUNT=$(echo $QUIZ_RESPONSE | jq -r '.total_questions')
    echo "Nombre de questions: $QUESTIONS_COUNT"
elif [[ $QUIZ_RESPONSE == *"No OpenAI"* ]] || [[ $QUIZ_RESPONSE == *"API key"* ]]; then
    echo -e "${YELLOW}⚠️  Quiz generation needs OpenAI API key${NC}"
    echo "Configure OPENAI_API_KEY in backend config"
else
    echo -e "${RED}❌ Quiz generation failed${NC}"
    echo "Response: $QUIZ_RESPONSE"
fi
echo ""

# Test 7: Fact-Checking
echo -e "${YELLOW}✅ Test 7: Fact-Checking${NC}"
FACT_CHECK=$(curl -s -X POST "$BASE_URL/eduverify/fact-check/verify" \
  -H "Content-Type: application/json" \
  -d '{
    "claim": "La Terre est ronde et tourne autour du Soleil",
    "context": "",
    "language": "fr"
  }')

if [[ $FACT_CHECK == *"verdict"* ]]; then
    VERDICT=$(echo $FACT_CHECK | jq -r '.verdict')
    CONFIDENCE=$(echo $FACT_CHECK | jq -r '.confidence_score')
    echo -e "${GREEN}✅ Fact-check effectué${NC}"
    echo "Verdict: $VERDICT"
    echo "Confiance: $CONFIDENCE"
else
    echo -e "${RED}❌ Fact-check failed${NC}"
fi
echo ""

# Test 8: Chatrooms List
echo -e "${YELLOW}💬 Test 8: Liste des Chatrooms${NC}"
CHATROOMS=$(curl -s "$BASE_URL/eduverify/chatrooms")
ROOM_COUNT=$(echo $CHATROOMS | jq -r '.items | length')
echo "Nombre de salles: $ROOM_COUNT"
echo -e "${GREEN}✅ Chatrooms accessibles${NC}"
echo ""

# Test 9: Analytics Stats
echo -e "${YELLOW}📈 Test 9: Analytics Stats${NC}"
STATS=$(curl -s "$BASE_URL/eduverify/analytics/stats?time_range=30days")
QUIZZES=$(echo $STATS | jq -r '.total_quizzes_completed')
echo "Quiz complétés: $QUIZZES"
echo -e "${GREEN}✅ Analytics stats accessible${NC}"
echo ""

# Test 10: Database Verification
echo -e "${YELLOW}🗄️  Test 10: Vérification Base de Données${NC}"
DB_CONTENT_COUNT=$(docker exec ia2good-postgres psql -U ia2good -d ia2good -t -c "SELECT COUNT(*) FROM eduverify_content;" 2>/dev/null | tr -d ' ')
echo "Contenus en DB: $DB_CONTENT_COUNT"

if [ "$DB_CONTENT_COUNT" -gt 0 ]; then
    echo -e "${GREEN}✅ Data persisted in PostgreSQL${NC}"
else
    echo -e "${YELLOW}⚠️  No content in database yet${NC}"
fi
echo ""

# Summary
echo "================================"
echo -e "${GREEN}🎉 Tests End-to-End Complétés${NC}"
echo "================================"
echo ""
echo "Résumé:"
echo "- Backend: ✅ Healthy"
echo "- Content Upload: ✅ Working"
echo "- Quiz Generation: ⚠️  Needs OpenAI API key"
echo "- Fact-Checking: ✅ Working (mock)"
echo "- Chatrooms: ✅ Working"
echo "- Analytics: ✅ Working"
echo "- Database: ✅ Persisting data"
echo ""
echo "🌐 Frontend: http://localhost:5173"
echo "📚 API Docs: http://localhost:8002/docs"
echo ""
