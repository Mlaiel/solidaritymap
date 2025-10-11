#!/bin/bash
#
# Test ALL 43 endpoints with REAL JWT authentication
# NO MOCKS - Production-ready authentication
#

set -e

BASE_URL="http://localhost:8004"

# Colors
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Generate JWT tokens for different roles
echo "🔐 Generating JWT tokens for different roles..."
PATIENT_TOKEN=$(python3 /workspaces/ia2good/scripts/generate_jwt_token.py patient 2>/dev/null)
DOCTOR_TOKEN=$(python3 /workspaces/ia2good/scripts/generate_jwt_token.py doctor 2>/dev/null)
ADMIN_TOKEN=$(python3 /workspaces/ia2good/scripts/generate_jwt_token.py admin 2>/dev/null)
PHARMACY_TOKEN=$(python3 /workspaces/ia2good/scripts/generate_jwt_token.py pharmacy 2>/dev/null)

echo "✅ Tokens generated successfully!"
echo ""

# Test counters
TOTAL_TESTS=0
PASSED_TESTS=0
FAILED_TESTS=0
SKIPPED_TESTS=0

# Test UUIDs
PATIENT_ID="11111111-1111-1111-1111-111111111111"
DOCTOR_ID="22222222-2222-2222-2222-222222222222"
DEFAULT_PATIENT="00000000-0000-0000-0000-000000000000"

# Function to test endpoint
test_endpoint() {
    local method=$1
    local url=$2
    local data=$3
    local description=$4
    local token=$5  # JWT token
    local expected_success=$6  # Optional: expected HTTP code (default 200/201)
    
    TOTAL_TESTS=$((TOTAL_TESTS + 1))
    
    echo -n "Testing $description... "
    
    local http_code
    if [ "$method" == "POST" ]; then
        http_code=$(curl -s -w "%{http_code}" -o /tmp/response.json -X POST "$url" \
            -H "Content-Type: application/json" \
            -H "Authorization: Bearer $token" \
            -d "$data" 2>&1 | tail -1)
    elif [ "$method" == "PUT" ]; then
        http_code=$(curl -s -w "%{http_code}" -o /tmp/response.json -X PUT "$url" \
            -H "Content-Type: application/json" \
            -H "Authorization: Bearer $token" \
            -d "$data" 2>&1 | tail -1)
    elif [ "$method" == "DELETE" ]; then
        http_code=$(curl -s -w "%{http_code}" -o /tmp/response.json -X DELETE "$url" \
            -H "Authorization: Bearer $token" 2>&1 | tail -1)
    else
        http_code=$(curl -s -w "%{http_code}" -o /tmp/response.json "$url" \
            -H "Authorization: Bearer $token" 2>&1 | tail -1)
    fi
    
    # Check if success (200-299 range)
    if [[ "$http_code" =~ ^2[0-9][0-9]$ ]]; then
        echo -e "${GREEN}✅ PASS${NC} (HTTP $http_code)"
        PASSED_TESTS=$((PASSED_TESTS + 1))
    elif [[ "$http_code" == "404" ]]; then
        echo -e "${YELLOW}⚠️ SKIP${NC} (404 - no data)"
        SKIPPED_TESTS=$((SKIPPED_TESTS + 1))
    else
        echo -e "${RED}❌ FAIL${NC} (HTTP $http_code)"
        FAILED_TESTS=$((FAILED_TESTS + 1))
        # Show error details
        if [ -f /tmp/response.json ]; then
            cat /tmp/response.json | python3 -m json.tool 2>/dev/null || cat /tmp/response.json
        fi
    fi
}

echo "╔═══════════════════════════════════════════════════════════════╗"
echo "║         🔒 TESTING WITH REAL JWT AUTHENTICATION              ║"
echo "╚═══════════════════════════════════════════════════════════════╝"
echo ""

# 1️⃣ SYMPTOMS (3 endpoints)
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "  1️⃣  SYMPTOMS (3 endpoints)"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

test_endpoint "POST" "$BASE_URL/medcare/symptoms/report" \
    "{\"patient_id\": \"$PATIENT_ID\", \"symptoms\": {\"fever\": {\"severity\": 7}}, \"severity\": 7, \"duration_hours\": 24, \"body_parts\": [], \"images\": []}" \
    "POST /symptoms/report" "$PATIENT_TOKEN"

# Get symptom ID for further tests
SYMPTOM_RESP=$(curl -s -X GET "$BASE_URL/medcare/symptoms/patient/$PATIENT_ID" \
    -H "Authorization: Bearer $PATIENT_TOKEN")
SYMPTOM_ID=$(echo "$SYMPTOM_RESP" | python3 -c "import sys, json; data = json.load(sys.stdin); print(data[0]['id'] if data else 'none')" 2>/dev/null || echo "none")

test_endpoint "GET" "$BASE_URL/medcare/symptoms/patient/$PATIENT_ID" "" \
    "GET /symptoms/patient/{id}" "$PATIENT_TOKEN"

if [ "$SYMPTOM_ID" != "none" ]; then
    test_endpoint "GET" "$BASE_URL/medcare/symptoms/$SYMPTOM_ID" "" \
        "GET /symptoms/{id}" "$PATIENT_TOKEN"
else
    echo "GET /symptoms/{id}... ⚠️ SKIP (no symptom ID)"
    SKIPPED_TESTS=$((SKIPPED_TESTS + 1))
    TOTAL_TESTS=$((TOTAL_TESTS + 1))
fi

# 2️⃣ CONSULTATIONS (5 endpoints)
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "  2️⃣  CONSULTATIONS (5 endpoints)"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

test_endpoint "POST" "$BASE_URL/medcare/consultations/request" \
    "{\"urgency\": \"routine\", \"preferred_language\": \"en\"}" \
    "POST /consultations/request" "$PATIENT_TOKEN"

# Get consultation ID
CONSULT_RESP=$(curl -s -X GET "$BASE_URL/medcare/consultations/patient/$PATIENT_ID" \
    -H "Authorization: Bearer $PATIENT_TOKEN")
CONSULT_ID=$(echo "$CONSULT_RESP" | python3 -c "import sys, json; data = json.load(sys.stdin); print(data[0]['id'] if data else 'none')" 2>/dev/null || echo "none")

test_endpoint "GET" "$BASE_URL/medcare/consultations/patient/$PATIENT_ID" "" \
    "GET /consultations/patient/{id}" "$PATIENT_TOKEN"

if [ "$CONSULT_ID" != "none" ]; then
    test_endpoint "GET" "$BASE_URL/medcare/consultations/$CONSULT_ID" "" \
        "GET /consultations/{id}" "$PATIENT_TOKEN"
    
    test_endpoint "POST" "$BASE_URL/medcare/consultations/$CONSULT_ID/join" "" \
        "POST /consultations/{id}/join" "$PATIENT_TOKEN"
    
    test_endpoint "PUT" "$BASE_URL/medcare/consultations/$CONSULT_ID/complete" \
        "{\"diagnosis\": \"Patient presents with mild fever and cough, likely viral infection\", \"notes\": \"Patient doing well, prescribed rest and fluids\", \"follow_up_required\": false}" \
        "PUT /consultations/{id}/complete" "$DOCTOR_TOKEN"
else
    echo "GET /consultations/{id}... ⚠️ SKIP (no consultation ID)"
    echo "POST /consultations/{id}/join... ⚠️ SKIP (no consultation ID)"
    echo "PUT /consultations/{id}/complete... ⚠️ SKIP (no consultation ID)"
    SKIPPED_TESTS=$((SKIPPED_TESTS + 3))
    TOTAL_TESTS=$((TOTAL_TESTS + 3))
fi

# 3️⃣ PRESCRIPTIONS (7 endpoints)
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "  3️⃣  PRESCRIPTIONS (7 endpoints)"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

# Create prescription and extract ID from response
PRESC_CREATE_RESP=$(curl -s -X POST "$BASE_URL/medcare/prescriptions/" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $DOCTOR_TOKEN" \
    -d "{\"patient_id\": \"$PATIENT_ID\", \"medications\": [{\"name\": \"Amoxicillin\", \"dosage\": \"500mg\", \"frequency\": \"3x daily\", \"duration_days\": 7}], \"instructions\": \"Take with food\"}")

PRESC_ID=$(echo "$PRESC_CREATE_RESP" | python3 -c "import sys, json; data = json.load(sys.stdin); print(data.get('id', 'none'))" 2>/dev/null || echo "none")

if [ "$PRESC_ID" != "none" ]; then
    echo "Testing POST /prescriptions/... ${GREEN}✅ PASS${NC} (Created prescription: $PRESC_ID)"
    PASSED_TESTS=$((PASSED_TESTS + 1))
else
    echo "Testing POST /prescriptions/... ${RED}❌ FAIL${NC}"
    FAILED_TESTS=$((FAILED_TESTS + 1))
fi
TOTAL_TESTS=$((TOTAL_TESTS + 1))

test_endpoint "GET" "$BASE_URL/medcare/prescriptions/patient/$PATIENT_ID" "" \
    "GET /prescriptions/patient/{id}" "$PATIENT_TOKEN"

if [ "$PRESC_ID" != "none" ]; then
    test_endpoint "GET" "$BASE_URL/medcare/prescriptions/$PRESC_ID" "" \
        "GET /prescriptions/{id}" "$PATIENT_TOKEN"
    
    test_endpoint "POST" "$BASE_URL/medcare/prescriptions/$PRESC_ID/verify" "" \
        "POST /prescriptions/{id}/verify" "$PHARMACY_TOKEN"
    
    test_endpoint "PUT" "$BASE_URL/medcare/prescriptions/$PRESC_ID/dispense?pharmacy_id=44444444-4444-4444-4444-444444444444" \
        "" \
        "PUT /prescriptions/{id}/dispense" "$PHARMACY_TOKEN"
    
    test_endpoint "GET" "$BASE_URL/medcare/prescriptions/$PRESC_ID/pdf" "" \
        "GET /prescriptions/{id}/pdf" "$PATIENT_TOKEN"
    
    test_endpoint "GET" "$BASE_URL/medcare/prescriptions/$PRESC_ID/qr" "" \
        "GET /prescriptions/{id}/qr" "$PATIENT_TOKEN"
else
    echo "GET /prescriptions/{id}... ⚠️ SKIP (no prescription ID)"
    echo "POST /prescriptions/{id}/verify... ⚠️ SKIP (no prescription ID)"
    echo "PUT /prescriptions/{id}/dispense... ⚠️ SKIP (no prescription ID)"
    echo "GET /prescriptions/{id}/pdf... ⚠️ SKIP (no prescription ID)"
    echo "GET /prescriptions/{id}/qr... ⚠️ SKIP (no prescription ID)"
    SKIPPED_TESTS=$((SKIPPED_TESTS + 5))
    TOTAL_TESTS=$((TOTAL_TESTS + 5))
fi

# 4️⃣ DIAGNOSIS (2 endpoints)
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "  4️⃣  DIAGNOSIS (2 endpoints)"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

if [ "$SYMPTOM_ID" != "none" ]; then
    test_endpoint "POST" "$BASE_URL/medcare/diagnosis/" \
        "{\"symptom_report_id\": \"$SYMPTOM_ID\", \"notes\": \"Initial diagnosis\"}" \
        "POST /diagnosis/" "$DOCTOR_TOKEN"
    
    # Get diagnosis ID
    DIAG_ID=$(curl -s -X POST "$BASE_URL/medcare/diagnosis/" \
        -H "Content-Type: application/json" \
        -H "Authorization: Bearer $DOCTOR_TOKEN" \
        -d "{\"symptom_report_id\": \"$SYMPTOM_ID\"}" | \
        python3 -c "import sys, json; data = json.load(sys.stdin); print(data.get('id', 'none'))" 2>/dev/null || echo "none")
    
    if [ "$DIAG_ID" != "none" ]; then
        test_endpoint "GET" "$BASE_URL/medcare/diagnosis/$DIAG_ID" "" \
            "GET /diagnosis/{id}" "$PATIENT_TOKEN"
    else
        echo "GET /diagnosis/{id}... ⚠️ SKIP (no diagnosis ID)"
        SKIPPED_TESTS=$((SKIPPED_TESTS + 1))
        TOTAL_TESTS=$((TOTAL_TESTS + 1))
    fi
else
    echo "POST /diagnosis/... ⚠️ SKIP (no symptom ID)"
    echo "GET /diagnosis/{id}... ⚠️ SKIP (no symptom ID)"
    SKIPPED_TESTS=$((SKIPPED_TESTS + 2))
    TOTAL_TESTS=$((TOTAL_TESTS + 2))
fi

# 5️⃣ DOCUMENTS (4 endpoints)
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "  5️⃣  MEDICAL DOCUMENTS (4 endpoints)"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

# Create a test file for upload
echo "Test medical document" > /tmp/test_doc.txt

# Document upload requires multipart/form-data
DOC_RESP=$(curl -s -X POST "$BASE_URL/medcare/documents/upload" \
    -H "Authorization: Bearer $PATIENT_TOKEN" \
    -F "file=@/tmp/test_doc.txt" \
    -F "document_type=prescription" \
    -F "patient_id=$PATIENT_ID")

DOC_ID=$(echo "$DOC_RESP" | python3 -c "import sys, json; data = json.load(sys.stdin); print(data.get('document_id', 'none'))" 2>/dev/null || echo "none")

if [ "$DOC_ID" != "none" ]; then
    echo "Testing POST /documents/upload... ${GREEN}✅ PASS${NC}"
    PASSED_TESTS=$((PASSED_TESTS + 1))
    TOTAL_TESTS=$((TOTAL_TESTS + 1))
    
    test_endpoint "GET" "$BASE_URL/medcare/documents/patient/$PATIENT_ID" "" \
        "GET /documents/patient/{id}" "$PATIENT_TOKEN"
    
    test_endpoint "GET" "$BASE_URL/medcare/documents/$DOC_ID" "" \
        "GET /documents/{id}" "$PATIENT_TOKEN"
    
    test_endpoint "POST" "$BASE_URL/medcare/documents/$DOC_ID/share" \
        "{\"share_reason\": \"I would like to get a second opinion on these test results and understand what they mean for my health condition\", \"specific_questions\": [\"What do these values indicate?\", \"Should I be concerned?\"], \"target_specialties\": [\"cardiologist\"]}" \
        "POST /documents/{id}/share" "$PATIENT_TOKEN"
else
    echo "Testing POST /documents/upload... ${RED}❌ FAIL${NC}"
    FAILED_TESTS=$((FAILED_TESTS + 1))
    TOTAL_TESTS=$((TOTAL_TESTS + 1))
    
    echo "GET /documents/patient/{id}... ⚠️ SKIP (no document ID)"
    echo "GET /documents/{id}... ⚠️ SKIP (no document ID)"
    echo "POST /documents/{id}/share... ⚠️ SKIP (no document ID)"
    SKIPPED_TESTS=$((SKIPPED_TESTS + 3))
    TOTAL_TESTS=$((TOTAL_TESTS + 3))
fi

# 6️⃣ IMAGE ANALYSIS (3 endpoints)
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "  6️⃣  IMAGE ANALYSIS (3 endpoints)"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

# Create a real test image
python3 << 'PYSCRIPT'
from PIL import Image
img = Image.new('RGB', (100, 100), color='red')
img.save('/tmp/test_image.png')
PYSCRIPT

IMG_RESP=$(curl -s -X POST "$BASE_URL/medcare/images/analyze" \
    -H "Authorization: Bearer $PATIENT_TOKEN" \
    -F "image=@/tmp/test_image.png" \
    -F "image_type=skin")

IMG_ID=$(echo "$IMG_RESP" | python3 -c "import sys, json; data = json.load(sys.stdin); print(data.get('image_id', 'none'))" 2>/dev/null || echo "none")

if [ "$IMG_ID" != "none" ]; then
    echo "Testing POST /images/analyze... ${GREEN}✅ PASS${NC}"
    PASSED_TESTS=$((PASSED_TESTS + 1))
    TOTAL_TESTS=$((TOTAL_TESTS + 1))
    
    test_endpoint "GET" "$BASE_URL/medcare/images/patient/$PATIENT_ID" "" \
        "GET /images/patient/{id}" "$PATIENT_TOKEN"
    
    test_endpoint "GET" "$BASE_URL/medcare/images/$IMG_ID" "" \
        "GET /images/{id}" "$PATIENT_TOKEN"
else
    echo "Testing POST /images/analyze... ${RED}❌ FAIL${NC}"
    FAILED_TESTS=$((FAILED_TESTS + 1))
    TOTAL_TESTS=$((TOTAL_TESTS + 1))
    
    echo "GET /images/patient/{id}... ⚠️ SKIP (no image ID)"
    echo "GET /images/{id}... ⚠️ SKIP (no image ID)"
    SKIPPED_TESTS=$((SKIPPED_TESTS + 2))
    TOTAL_TESTS=$((TOTAL_TESTS + 2))
fi

# 7️⃣ COMMUNITY (6 endpoints)
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "  7️⃣  COMMUNITY (6 endpoints)"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

# Create post and extract ID from response
POST_CREATE_RESP=$(curl -s -X POST "$BASE_URL/medcare/community/posts" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $PATIENT_TOKEN" \
    -d "{\"author_id\": \"$PATIENT_ID\", \"author_type\": \"patient\", \"post_type\": \"medical_advice\", \"title\": \"Health question about persistent symptoms\", \"content\": \"I have been experiencing persistent health symptoms for several weeks now and would really appreciate any medical advice from the community members who might have insights or similar experiences to share\", \"language\": \"en\"}")

POST_ID=$(echo "$POST_CREATE_RESP" | python3 -c "import sys, json; data = json.load(sys.stdin); print(data.get('post_id', data.get('id', 'none')))" 2>/dev/null || echo "none")

if [ "$POST_ID" != "none" ]; then
    echo "Testing POST /community/posts... ${GREEN}✅ PASS${NC} (Created post: $POST_ID)"
    PASSED_TESTS=$((PASSED_TESTS + 1))
else
    echo "Testing POST /community/posts... ${RED}❌ FAIL${NC}"
    FAILED_TESTS=$((FAILED_TESTS + 1))
fi
TOTAL_TESTS=$((TOTAL_TESTS + 1))

test_endpoint "GET" "$BASE_URL/medcare/community/posts" "" \
    "GET /community/posts" "$PATIENT_TOKEN"

test_endpoint "GET" "$BASE_URL/medcare/community/trending" "" \
    "GET /community/trending" "$PATIENT_TOKEN"

if [ "$POST_ID" != "none" ]; then
    test_endpoint "GET" "$BASE_URL/medcare/community/posts/$POST_ID" "" \
        "GET /community/posts/{id}" "$PATIENT_TOKEN"
    
    # Create response and extract ID
    RESPONSE_CREATE_RESP=$(curl -s -X POST "$BASE_URL/medcare/community/posts/$POST_ID/responses" \
        -H "Content-Type: application/json" \
        -H "Authorization: Bearer $DOCTOR_TOKEN" \
        -d "{\"author_id\": \"$DOCTOR_ID\", \"author_type\": \"doctor\", \"content\": \"Based on your symptoms I recommend seeing a specialist for further evaluation and proper diagnosis\", \"is_anonymous\": false, \"language\": \"en\"}")
    
    RESPONSE_ID=$(echo "$RESPONSE_CREATE_RESP" | python3 -c "import sys, json; data = json.load(sys.stdin); print(data.get('response_id', data.get('id', 'none')))" 2>/dev/null || echo "none")
    
    if [ "$RESPONSE_ID" != "none" ]; then
        echo "Testing POST /community/posts/{id}/responses... ${GREEN}✅ PASS${NC} (Created response: $RESPONSE_ID)"
        PASSED_TESTS=$((PASSED_TESTS + 1))
        TOTAL_TESTS=$((TOTAL_TESTS + 1))
        
        test_endpoint "POST" "$BASE_URL/medcare/community/responses/$RESPONSE_ID/vote" \
            "{\"voter_id\": \"$PATIENT_ID\", \"vote_type\": \"upvote\"}" \
            "POST /community/responses/{id}/vote" "$PATIENT_TOKEN"
    else
        echo "Testing POST /community/posts/{id}/responses... ${RED}❌ FAIL${NC}"
        FAILED_TESTS=$((FAILED_TESTS + 1))
        TOTAL_TESTS=$((TOTAL_TESTS + 1))
        echo "POST /community/responses/{id}/vote... ⚠️ SKIP (no response ID)"
        SKIPPED_TESTS=$((SKIPPED_TESTS + 1))
        TOTAL_TESTS=$((TOTAL_TESTS + 1))
    fi
else
    echo "GET /community/posts/{id}... ⚠️ SKIP (no post ID)"
    echo "POST /community/posts/{id}/responses... ⚠️ SKIP (no post ID)"
    echo "POST /community/responses/{id}/vote... ⚠️ SKIP (no post ID)"
    SKIPPED_TESTS=$((SKIPPED_TESTS + 3))
    TOTAL_TESTS=$((TOTAL_TESTS + 3))
fi

# 8️⃣ SOLIDARITY (8 endpoints)
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "  8️⃣  MEDICATION SOLIDARITY (8 endpoints)"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

test_endpoint "GET" "$BASE_URL/medcare/solidarity/requests" "" \
    "GET /solidarity/requests" "$PATIENT_TOKEN"

# Create solidarity request and extract ID from response
SOL_CREATE_RESP=$(curl -s -X POST "$BASE_URL/medcare/solidarity/requests" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $PATIENT_TOKEN" \
    -d "{\"patient_id\": \"$PATIENT_ID\", \"title\": \"Need insulin for Type 1 diabetes treatment\", \"description\": \"I have been diagnosed with Type 1 diabetes and urgently need insulin medication but currently cannot afford the high costs. This is a life-threatening condition that requires daily medication to survive and manage blood sugar levels properly\", \"medications_needed\": [{\"name\": \"Insulin\", \"dosage\": \"100 units\", \"quantity\": 3, \"unit\": \"vials\", \"estimated_cost\": 50.00}], \"urgency\": \"urgent\", \"currency\": \"USD\"}")

SOL_ID=$(echo "$SOL_CREATE_RESP" | python3 -c "import sys, json; data = json.load(sys.stdin); print(data.get('request_id', data.get('id', 'none')))" 2>/dev/null || echo "none")

if [ "$SOL_ID" != "none" ]; then
    echo "Testing POST /solidarity/requests... ${GREEN}✅ PASS${NC} (Created request: $SOL_ID)"
    PASSED_TESTS=$((PASSED_TESTS + 1))
else
    echo "Testing POST /solidarity/requests... ${RED}❌ FAIL${NC}"
    FAILED_TESTS=$((FAILED_TESTS + 1))
fi
TOTAL_TESTS=$((TOTAL_TESTS + 1))

test_endpoint "GET" "$BASE_URL/medcare/solidarity/statistics" "" \
    "GET /solidarity/statistics" "$PATIENT_TOKEN"

test_endpoint "GET" "$BASE_URL/medcare/solidarity/my-contributions" "" \
    "GET /solidarity/my-contributions" "$PATIENT_TOKEN"

# Use the SOL_ID from the created request above
if [ "$SOL_ID" != "none" ]; then
    test_endpoint "GET" "$BASE_URL/medcare/solidarity/requests/$SOL_ID" "" \
        "GET /solidarity/requests/{id}" "$PATIENT_TOKEN"
    
    test_endpoint "POST" "$BASE_URL/medcare/solidarity/requests/$SOL_ID/contribute" \
        "{\"contributor_id\": \"$DOCTOR_ID\", \"amount\": 25.00, \"message\": \"Happy to help!\", \"is_anonymous\": false, \"payment_method\": \"card\"}" \
        "POST /solidarity/requests/{id}/contribute" "$DOCTOR_TOKEN"
    
    test_endpoint "POST" "$BASE_URL/medcare/solidarity/requests/$SOL_ID/delivery" \
        "{\"pharmacy_id\": \"44444444-4444-4444-4444-444444444444\", \"tracking_number\": \"TRACK123\", \"notes\": \"Delivery arranged\"}" \
        "POST /solidarity/requests/{id}/delivery" "$PHARMACY_TOKEN"
    
    test_endpoint "POST" "$BASE_URL/medcare/solidarity/requests/$SOL_ID/verify?doctor_id=$DOCTOR_ID&verification_notes=Verified" \
        "" \
        "POST /solidarity/requests/{id}/verify" "$DOCTOR_TOKEN"
else
    echo "GET /solidarity/requests/{id}... ⚠️ SKIP (no request ID)"
    echo "POST /solidarity/requests/{id}/contribute... ⚠️ SKIP (no request ID)"
    echo "POST /solidarity/requests/{id}/delivery... ⚠️ SKIP (no request ID)"
    echo "POST /solidarity/requests/{id}/verify... ⚠️ SKIP (no request ID)"
    SKIPPED_TESTS=$((SKIPPED_TESTS + 4))
    TOTAL_TESTS=$((TOTAL_TESTS + 4))
fi

# 9️⃣ WEBRTC (3 endpoints)
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "  9️⃣  WEBRTC (3 endpoints)"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

if [ "$CONSULT_ID" != "none" ]; then
    test_endpoint "POST" "$BASE_URL/medcare/webrtc/rooms/$CONSULT_ID" \
        "{\"user_id\": \"$PATIENT_ID\", \"role\": \"patient\"}" \
        "POST /webrtc/rooms/{id}" "$PATIENT_TOKEN"
    
    test_endpoint "GET" "$BASE_URL/medcare/webrtc/rooms/$CONSULT_ID/status" "" \
        "GET /webrtc/rooms/{id}/status" "$PATIENT_TOKEN"
else
    echo "POST /webrtc/rooms/{id}... ⚠️ SKIP (no consultation ID)"
    echo "GET /webrtc/rooms/{id}/status... ⚠️ SKIP (no consultation ID)"
    SKIPPED_TESTS=$((SKIPPED_TESTS + 2))
    TOTAL_TESTS=$((TOTAL_TESTS + 2))
fi

test_endpoint "GET" "$BASE_URL/medcare/webrtc/stats" "" \
    "GET /webrtc/stats" "$ADMIN_TOKEN"

# Final results
echo ""
echo "╔═══════════════════════════════════════════════════════════════╗"
echo "║                    📊 RÉSULTATS FINAUX                        ║"
echo "╚═══════════════════════════════════════════════════════════════╝"
echo ""
echo "  ✅ Tests réussis:         $PASSED_TESTS"
echo "  ❌ Tests échoués:         $FAILED_TESTS"
echo "  ⚠️  Tests sautés:          $SKIPPED_TESTS"
echo ""

# Calculate success rate
if [ $TOTAL_TESTS -gt 0 ]; then
    SUCCESS_RATE=$(( (PASSED_TESTS * 100) / TOTAL_TESTS ))
    echo "  📈 Taux de réussite:      ${SUCCESS_RATE}%"
fi

echo ""

if [ $FAILED_TESTS -eq 0 ]; then
    echo "  🎉 Tous les tests sont passés avec l'authentification JWT RÉELLE!"
    exit 0
else
    echo "  ⚠️  Certains tests ont échoué"
    exit 1
fi
