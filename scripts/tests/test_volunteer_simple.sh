#!/bin/bash

TOKEN=$(python /workspaces/ia2good/scripts/generate_ia2good_token.py volunteer 2>/dev/null)

echo "Testing POST /volunteers..."
curl -s "http://localhost:8001/api/v1/ia2good/volunteers" \
  -X POST \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $TOKEN" \
  -d '{
    "location": {"latitude": 48.8566, "longitude": 2.3522},
    "address": "123 Rue de Rivoli",
    "city": "Paris",
    "country": "France",
    "skills": ["first_aid", "translation"],
    "languages": ["fr", "en"],
    "max_distance_km": 15
  }'

echo ""
echo ""
echo "Testing GET /volunteers..."
curl -s "http://localhost:8001/api/v1/ia2good/volunteers?limit=3" \
  -H "Authorization: Bearer $TOKEN"
