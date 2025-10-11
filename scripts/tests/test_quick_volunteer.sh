#!/bin/bash

TOKEN=$(python /workspaces/ia2good/scripts/generate_ia2good_token.py volunteer 2>/dev/null)

echo "Testing volunteer profile creation..."
echo ""

curl -s "http://localhost:8001/api/v1/ia2good/volunteers" \
  -X POST \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $TOKEN" \
  -d '{
    "user_id": "55555555-5555-5555-5555-555555555555",
    "location": {"latitude": 48.8566, "longitude": 2.3522},
    "address": "123 Rue de Rivoli",
    "city": "Paris",
    "country": "France",
    "skills": ["first_aid", "translation"],
    "languages": ["fr", "en"],
    "certifications": {"first_aid": "valid"},
    "max_distance_km": 10,
    "availability_schedule": {"monday": ["09:00-17:00"]},
    "preferred_case_types": ["medical", "food"]
  }' | jq .

echo ""
echo "Testing volunteer listing..."
curl -s "http://localhost:8001/api/v1/ia2good/volunteers?limit=5" \
  -H "Authorization: Bearer $TOKEN" | jq .
