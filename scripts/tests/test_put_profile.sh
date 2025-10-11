#!/bin/bash

TOKEN=$(python /workspaces/ia2good/scripts/generate_ia2good_token.py volunteer 2>/dev/null)

echo "Testing PUT /volunteers/me/profile..."
curl -X PUT "http://localhost:8001/api/v1/ia2good/volunteers/me/profile" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "bio": "Updated bio test",
    "skills": ["first_aid", "translation"]
  }' \
  -s -w "\nHTTP Status: %{http_code}\n"
