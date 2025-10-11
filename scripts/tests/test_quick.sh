#!/bin/bash

# Quick test - no blocking
set -e

API_BASE_URL="http://localhost:8001"
API_PREFIX="/api/v1/ia2good"
TOKEN=""

echo "=========================================="
echo "QUICK TEST - VOLUNTEER MODULE"
echo "=========================================="

# 1. Santé du serveur
echo -n "[1] Health check... "
STATUS=$(curl -s -o /dev/null -w "%{http_code}" "${API_BASE_URL}${API_PREFIX}/health" || echo "000")
if [ "$STATUS" = "200" ]; then
    echo "✓ OK"
else
    echo "✗ FAILED (Status: $STATUS)"
    exit 1
fi

# 2. Register
echo -n "[2] Register user... "
REGISTER_RESPONSE=$(curl -s -X POST "${API_BASE_URL}${API_PREFIX}/auth/register" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test'$(date +%s)'@test.com",
    "password": "Test123!@#",
    "name": "Test User",
    "role": "volunteer"
  }')
STATUS=$?
if [ $STATUS -eq 0 ]; then
    TOKEN=$(echo "$REGISTER_RESPONSE" | grep -o '"access_token":"[^"]*"' | cut -d'"' -f4)
    if [ -n "$TOKEN" ]; then
        echo "✓ OK (Token: ${TOKEN:0:20}...)"
    else
        echo "✗ NO TOKEN"
        exit 1
    fi
else
    echo "✗ FAILED"
    exit 1
fi

# 3. Get Profile
echo -n "[3] GET /volunteers/me... "
STATUS=$(curl -s -o /dev/null -w "%{http_code}" \
  -H "Authorization: Bearer $TOKEN" \
  "${API_BASE_URL}${API_PREFIX}/volunteers/me")
if [ "$STATUS" = "200" ] || [ "$STATUS" = "404" ]; then
    echo "✓ OK (Status: $STATUS)"
else
    echo "✗ FAILED (Status: $STATUS)"
fi

# 4. Create Profile
echo -n "[4] POST /volunteers... "
STATUS=$(curl -s -o /dev/null -w "%{http_code}" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  "${API_BASE_URL}${API_PREFIX}/volunteers" \
  -d '{
    "availability": "weekends",
    "location": {"type": "Point", "coordinates": [2.3522, 48.8566]},
    "skills": ["medical", "translation"]
  }')
if [ "$STATUS" = "200" ] || [ "$STATUS" = "201" ]; then
    echo "✓ OK (Status: $STATUS)"
else
    echo "✗ FAILED (Status: $STATUS)"
fi

# 5. Update Profile
echo -n "[5] PUT /volunteers/me/profile... "
STATUS=$(curl -s -o /dev/null -w "%{http_code}" \
  -X PUT \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  "${API_BASE_URL}${API_PREFIX}/volunteers/me/profile" \
  -d '{
    "bio": "Updated bio",
    "skills": ["medical", "translation", "driving"]
  }')
if [ "$STATUS" = "200" ]; then
    echo "✓ OK"
else
    echo "✗ FAILED (Status: $STATUS)"
fi

# 6. Get Assignments
echo -n "[6] GET /assignments/me... "
STATUS=$(curl -s -o /dev/null -w "%{http_code}" \
  -H "Authorization: Bearer $TOKEN" \
  "${API_BASE_URL}${API_PREFIX}/assignments/me")
if [ "$STATUS" = "200" ]; then
    echo "✓ OK"
else
    echo "✗ FAILED (Status: $STATUS)"
fi

# 7. Create Case
echo -n "[7] POST /cases... "
CASE_RESPONSE=$(curl -s -X POST \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  "${API_BASE_URL}${API_PREFIX}/cases" \
  -d '{
    "title": "Test Case",
    "description": "Test description",
    "type": "medical",
    "urgency_level": 7,
    "location": {"type": "Point", "coordinates": [2.3522, 48.8566]}
  }')
CASE_ID=$(echo "$CASE_RESPONSE" | grep -o '"id":"[^"]*"' | head -1 | cut -d'"' -f4)
if [ -n "$CASE_ID" ]; then
    echo "✓ OK (ID: $CASE_ID)"
else
    echo "✗ FAILED"
fi

# 8. Get Cases
echo -n "[8] GET /cases... "
STATUS=$(curl -s -o /dev/null -w "%{http_code}" \
  -H "Authorization: Bearer $TOKEN" \
  "${API_BASE_URL}${API_PREFIX}/cases")
if [ "$STATUS" = "200" ]; then
    echo "✓ OK"
else
    echo "✗ FAILED (Status: $STATUS)"
fi

# 9. Get Analytics
echo -n "[9] GET /analytics/platform... "
STATUS=$(curl -s -o /dev/null -w "%{http_code}" \
  -H "Authorization: Bearer $TOKEN" \
  "${API_BASE_URL}${API_PREFIX}/analytics/platform")
if [ "$STATUS" = "200" ]; then
    echo "✓ OK"
else
    echo "✗ FAILED (Status: $STATUS)"
fi

# 10. Nearby Cases
echo -n "[10] GET /geolocation/nearby-cases... "
STATUS=$(curl -s -o /dev/null -w "%{http_code}" \
  -H "Authorization: Bearer $TOKEN" \
  "${API_BASE_URL}${API_PREFIX}/geolocation/nearby-cases?lat=48.8566&lon=2.3522&radius=10000")
if [ "$STATUS" = "200" ]; then
    echo "✓ OK"
else
    echo "✗ FAILED (Status: $STATUS)"
fi

echo ""
echo "=========================================="
echo "✓ QUICK TEST COMPLETED"
echo "=========================================="
