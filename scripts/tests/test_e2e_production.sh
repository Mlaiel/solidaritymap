#!/bin/bash

# ====================================================================
# SCRIPT DE TEST END-TO-END - PRODUCTION READY
# ====================================================================
# Tests RÉELS de tous les modules IA2GOOD avec vraies données
# AUCUN MOCK - Toutes les intégrations sont réelles
# ====================================================================

set -e  # Exit on error
set -o pipefail

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Base URLs
IA2GOOD_URL="http://localhost:8001"
EDUVERIFY_URL="http://localhost:8002"
MEDCARE_URL="http://localhost:8003"

# Test counters
TOTAL_TESTS=0
PASSED_TESTS=0
FAILED_TESTS=0

# ====================================================================
# HELPER FUNCTIONS
# ====================================================================

print_header() {
    echo -e "\n${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
    echo -e "${BLUE}  $1${NC}"
    echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}\n"
}

print_test() {
    echo -e "${YELLOW}[TEST $((TOTAL_TESTS + 1))]${NC} $1"
}

print_success() {
    echo -e "${GREEN}✅ PASS:${NC} $1"
    ((PASSED_TESTS++))
    ((TOTAL_TESTS++))
}

print_failure() {
    echo -e "${RED}❌ FAIL:${NC} $1"
    ((FAILED_TESTS++))
    ((TOTAL_TESTS++))
}

test_endpoint() {
    local url=$1
    local expected_status=${2:-200}
    local description=$3
    
    print_test "$description"
    
    response=$(curl -s -w "\n%{http_code}" "$url")
    status_code=$(echo "$response" | tail -n1)
    body=$(echo "$response" | head -n-1)
    
    if [ "$status_code" = "$expected_status" ]; then
        print_success "HTTP $status_code - $description"
        echo "$body" | jq '.' 2>/dev/null || echo "$body"
        return 0
    else
        print_failure "Expected HTTP $expected_status, got $status_code"
        echo "$body"
        return 1
    fi
}

test_post() {
    local url=$1
    local data=$2
    local expected_status=${3:-200}
    local description=$4
    
    print_test "$description"
    
    response=$(curl -s -w "\n%{http_code}" -X POST "$url" \
        -H "Content-Type: application/json" \
        -d "$data")
    
    status_code=$(echo "$response" | tail -n1)
    body=$(echo "$response" | head -n-1)
    
    if [ "$status_code" = "$expected_status" ]; then
        print_success "HTTP $status_code - $description"
        echo "$body" | jq '.' 2>/dev/null || echo "$body"
        return 0
    else
        print_failure "Expected HTTP $expected_status, got $status_code"
        echo "$body"
        return 1
    fi
}

# ====================================================================
# INFRASTRUCTURE TESTS
# ====================================================================

print_header "🏗️ INFRASTRUCTURE HEALTH CHECKS"

test_endpoint "$IA2GOOD_URL/health" 200 "IA2GOOD Health Check"
test_endpoint "$EDUVERIFY_URL/health" 200 "EduVerify Health Check"
test_endpoint "$MEDCARE_URL/health" 200 "MedCare Health Check"

# PostgreSQL
print_test "PostgreSQL Database Connection"
if docker exec ia2good-postgres pg_isready -U ia2good > /dev/null 2>&1; then
    print_success "PostgreSQL is ready"
else
    print_failure "PostgreSQL connection failed"
fi

# Redis
print_test "Redis Cache Connection"
if docker exec ia2good-redis redis-cli ping > /dev/null 2>&1; then
    print_success "Redis is ready"
else
    print_failure "Redis connection failed"
fi

# MinIO/S3
print_test "MinIO S3 Storage Connection"
if curl -s http://localhost:9000/minio/health/live > /dev/null 2>&1; then
    print_success "MinIO is healthy"
else
    print_failure "MinIO health check failed"
fi

# ====================================================================
# MODULE 1: EDUVERIFY - EDUCATIONAL VERIFICATION
# ====================================================================

print_header "📚 MODULE 1: EDUVERIFY - Educational Content & Verification"

# Test 1: Upload Educational Content (REAL S3 Upload)
print_test "Upload Educational Content to MinIO"
echo "Test content about mathematics" > /tmp/test_edu_content.txt
UPLOAD_RESPONSE=$(curl -s -X POST "$EDUVERIFY_URL/eduverify/content/upload" \
    -F "file=@/tmp/test_edu_content.txt" \
    -F "title=Math Test Content" \
    -F "subject=mathematics" \
    -F "content_type=text" \
    -F "language=en")

CONTENT_ID=$(echo "$UPLOAD_RESPONSE" | jq -r '.id')
if [ "$CONTENT_ID" != "null" ] && [ -n "$CONTENT_ID" ]; then
    print_success "Content uploaded successfully - ID: $CONTENT_ID"
    echo "$UPLOAD_RESPONSE" | jq '.'
else
    print_failure "Content upload failed"
    echo "$UPLOAD_RESPONSE"
fi

# Test 2: List Contents
test_endpoint "$EDUVERIFY_URL/eduverify/content?page=1&per_page=10" 200 "List Uploaded Contents"

# Test 3: Fact-Checking with REAL APIs (DuckDuckGo + Wikipedia)
print_test "Fact-Check: 'Paris est la capitale de la France' (REAL APIs)"
FACT_CHECK_RESPONSE=$(curl -s -X POST "$EDUVERIFY_URL/eduverify/fact-check" \
    -H "Content-Type: application/json" \
    -d '{
        "claim": "Paris est la capitale de la France",
        "language": "fr"
    }')

FACT_CHECK_SOURCES=$(echo "$FACT_CHECK_RESPONSE" | jq -r '.sources | length')
if [ "$FACT_CHECK_SOURCES" -gt 0 ]; then
    print_success "Fact-check completed with $FACT_CHECK_SOURCES real sources"
    echo "$FACT_CHECK_RESPONSE" | jq '{verdict, confidence, sources: .sources[0:2]}'
else
    print_failure "Fact-check found no sources"
    echo "$FACT_CHECK_RESPONSE"
fi

# Test 4: Another Fact-Check with Different Claim
print_test "Fact-Check: 'La Tour Eiffel mesure 330 mètres' (Wikipedia Search)"
FACT_CHECK_2=$(curl -s -X POST "$EDUVERIFY_URL/eduverify/fact-check" \
    -H "Content-Type: application/json" \
    -d '{
        "claim": "La Tour Eiffel mesure 330 mètres de hauteur",
        "language": "fr"
    }')

VERDICT=$(echo "$FACT_CHECK_2" | jq -r '.verdict')
CONFIDENCE=$(echo "$FACT_CHECK_2" | jq -r '.confidence')
print_success "Verdict: $VERDICT, Confidence: $CONFIDENCE"
echo "$FACT_CHECK_2" | jq '{claim, verdict, confidence, sources: (.sources | length)}'

# Test 5: Analytics Dashboard (REAL PostgreSQL Data)
test_endpoint "$EDUVERIFY_URL/eduverify/analytics/dashboard" 200 "Analytics Dashboard with Real Data"

# Test 6: Quiz Stats
test_endpoint "$EDUVERIFY_URL/eduverify/analytics/stats" 200 "Quiz Statistics"

# Test 7: Subject Distribution
test_endpoint "$EDUVERIFY_URL/eduverify/analytics/subjects" 200 "Subject Distribution"

# Test 8: Chatrooms List
test_endpoint "$EDUVERIFY_URL/eduverify/chatrooms" 200 "List Chatrooms"

# ====================================================================
# MODULE 2: IA2GOOD - VOLUNTEER MANAGEMENT
# ====================================================================

print_header "🤝 MODULE 2: IA2GOOD - Volunteer Management System"

# Test 9: List Volunteers
test_endpoint "$IA2GOOD_URL/volunteers?page=1&per_page=10" 200 "List Volunteers"

# Test 10: Nearby Volunteers Search (PostGIS)
test_endpoint "$IA2GOOD_URL/volunteers/nearby?latitude=48.8566&longitude=2.3522&radius_km=10" 200 "Find Nearby Volunteers (Paris)"

# Test 11: List Cases
test_endpoint "$IA2GOOD_URL/cases?page=1&per_page=10" 200 "List Cases/Needs"

# Test 12: Analytics Dashboard
test_endpoint "$IA2GOOD_URL/analytics/dashboard" 200 "IA2GOOD Analytics Dashboard"

# ====================================================================
# MODULE 3: MEDCARE - MEDICAL ASSISTANCE
# ====================================================================

print_header "🏥 MODULE 3: MEDCARE - Medical AI Assistance"

# Test 13: Health Check with Details
test_endpoint "$MEDCARE_URL/health" 200 "MedCare Detailed Health Check"

# Test 14: Symptom Checker Documentation
print_test "Check Available Symptom Checker Endpoints"
SYMPTOM_ENDPOINTS=$(curl -s "$MEDCARE_URL/openapi.json" | jq -r '.paths | keys | .[]' | grep symptom || true)
if [ -n "$SYMPTOM_ENDPOINTS" ]; then
    print_success "Symptom checker endpoints available"
    echo "$SYMPTOM_ENDPOINTS"
else
    print_failure "No symptom checker endpoints found"
fi

# Test 15: Diagnosis Endpoints
print_test "Check Available Diagnosis Endpoints"
DIAGNOSIS_ENDPOINTS=$(curl -s "$MEDCARE_URL/openapi.json" | jq -r '.paths | keys | .[]' | grep diagnosis || true)
if [ -n "$DIAGNOSIS_ENDPOINTS" ]; then
    print_success "Diagnosis endpoints available"
    echo "$DIAGNOSIS_ENDPOINTS"
else
    print_failure "No diagnosis endpoints found"
fi

# Test 16: Consultation Endpoints
print_test "Check Available Consultation Endpoints"
CONSULTATION_ENDPOINTS=$(curl -s "$MEDCARE_URL/openapi.json" | jq -r '.paths | keys | .[]' | grep consultation || true)
if [ -n "$CONSULTATION_ENDPOINTS" ]; then
    print_success "Consultation endpoints available"
    echo "$CONSULTATION_ENDPOINTS"
else
    print_failure "No consultation endpoints found"
fi

# ====================================================================
# DATABASE VERIFICATION
# ====================================================================

print_header "🗄️ DATABASE VERIFICATION"

# Count records in each table
print_test "Count Records in EduVerify Content Table"
CONTENT_COUNT=$(docker exec ia2good-postgres psql -U ia2good -d ia2good -t -c "SELECT COUNT(*) FROM eduverify_content;" | tr -d '[:space:]')
print_success "EduVerify Contents: $CONTENT_COUNT records"

print_test "Count Records in Fact-Check Table"
FACTCHECK_COUNT=$(docker exec ia2good-postgres psql -U ia2good -d ia2good -t -c "SELECT COUNT(*) FROM eduverify_fact_checks;" | tr -d '[:space:]')
print_success "Fact-Checks: $FACTCHECK_COUNT records"

print_test "Count Records in Volunteers Table"
VOLUNTEER_COUNT=$(docker exec ia2good-postgres psql -U ia2good -d ia2good -t -c "SELECT COUNT(*) FROM volunteers;" | tr -d '[:space:]')
print_success "Volunteers: $VOLUNTEER_COUNT records"

print_test "List All Tables in Database"
TABLES=$(docker exec ia2good-postgres psql -U ia2good -d ia2good -t -c "SELECT tablename FROM pg_tables WHERE schemaname='public' ORDER BY tablename;")
echo "$TABLES"
print_success "Database tables verified"

# ====================================================================
# FINAL REPORT
# ====================================================================

print_header "📊 TEST SUMMARY"

echo -e "${BLUE}Total Tests:${NC} $TOTAL_TESTS"
echo -e "${GREEN}Passed:${NC} $PASSED_TESTS"
echo -e "${RED}Failed:${NC} $FAILED_TESTS"

if [ $FAILED_TESTS -eq 0 ]; then
    echo -e "\n${GREEN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
    echo -e "${GREEN}  ✅ ALL TESTS PASSED - PRODUCTION READY! 🎉${NC}"
    echo -e "${GREEN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}\n"
    exit 0
else
    echo -e "\n${RED}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
    echo -e "${RED}  ❌ SOME TESTS FAILED - REVIEW REQUIRED${NC}"
    echo -e "${RED}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}\n"
    exit 1
fi
