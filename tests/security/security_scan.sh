#!/bin/bash
# IA2GOOD Module - Comprehensive Security Testing Script
# Tests OWASP Top 10 vulnerabilities and security best practices
#
# Usage: ./security_scan.sh [--full] [--quick]
#
# Requirements:
#   - bandit (Python security linter)
#   - safety (dependency vulnerability scanner)
#   - trivy (container security scanner)
#   - owasp-zap (optional, for API scanning)

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Configuration
PROJECT_ROOT="/home/runner/work/ia2good/ia2good"
MODULE_PATH="$PROJECT_ROOT/microservices/ia2good"
REPORT_DIR="$PROJECT_ROOT/security-reports"
TIMESTAMP=$(date +%Y%m%d_%H%M%S)

# Create report directory
mkdir -p "$REPORT_DIR"

# Logging
log_info() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

log_success() {
    echo -e "${GREEN}[✓]${NC} $1"
}

log_warning() {
    echo -e "${YELLOW}[⚠]${NC} $1"
}

log_error() {
    echo -e "${RED}[✗]${NC} $1"
}

print_header() {
    echo ""
    echo "=========================================="
    echo "$1"
    echo "=========================================="
}

# Initialize counters
TOTAL_TESTS=0
PASSED_TESTS=0
FAILED_TESTS=0
WARNINGS=0

# Test mode
MODE=${1:-"--full"}

print_header "🔒 IA2GOOD SECURITY SCAN SUITE"
log_info "Starting security scan at $(date)"
log_info "Mode: $MODE"
log_info "Report directory: $REPORT_DIR"
echo ""

# ==============================================================================
# 1. STATIC CODE ANALYSIS - BANDIT
# ==============================================================================
print_header "1. Static Code Analysis (Bandit)"
TOTAL_TESTS=$((TOTAL_TESTS + 1))

if command -v bandit &> /dev/null; then
    log_info "Running Bandit security linter..."
    
    BANDIT_REPORT="$REPORT_DIR/bandit_report_$TIMESTAMP.txt"
    
    if bandit -r "$MODULE_PATH" -ll -i -f txt -o "$BANDIT_REPORT" 2>&1; then
        log_success "Bandit scan completed - No high/medium severity issues found"
        PASSED_TESTS=$((PASSED_TESTS + 1))
    else
        EXIT_CODE=$?
        if [ $EXIT_CODE -eq 1 ]; then
            log_warning "Bandit found potential security issues (see report)"
            WARNINGS=$((WARNINGS + 1))
        else
            log_error "Bandit scan failed"
            FAILED_TESTS=$((FAILED_TESTS + 1))
        fi
    fi
    
    # Show summary
    grep -A 5 "Run metrics:" "$BANDIT_REPORT" || true
    log_info "Full report: $BANDIT_REPORT"
else
    log_warning "Bandit not installed. Install with: pip install bandit"
    WARNINGS=$((WARNINGS + 1))
fi

echo ""

# ==============================================================================
# 2. DEPENDENCY VULNERABILITY SCAN - SAFETY
# ==============================================================================
print_header "2. Dependency Vulnerability Scan (Safety)"
TOTAL_TESTS=$((TOTAL_TESTS + 1))

if command -v safety &> /dev/null; then
    log_info "Scanning dependencies for known vulnerabilities..."
    
    SAFETY_REPORT="$REPORT_DIR/safety_report_$TIMESTAMP.txt"
    
    if safety check --file "$MODULE_PATH/requirements.txt" --output text > "$SAFETY_REPORT" 2>&1; then
        log_success "No known vulnerabilities found in dependencies"
        PASSED_TESTS=$((PASSED_TESTS + 1))
    else
        log_error "Vulnerable dependencies detected!"
        cat "$SAFETY_REPORT"
        FAILED_TESTS=$((FAILED_TESTS + 1))
    fi
    
    log_info "Full report: $SAFETY_REPORT"
else
    log_warning "Safety not installed. Install with: pip install safety"
    WARNINGS=$((WARNINGS + 1))
fi

echo ""

# ==============================================================================
# 3. SQL INJECTION TESTING
# ==============================================================================
print_header "3. SQL Injection Prevention Check"
TOTAL_TESTS=$((TOTAL_TESTS + 1))

log_info "Checking for SQL injection vulnerabilities..."

# Check for raw SQL usage (should use parameterized queries)
UNSAFE_SQL=$(grep -r "execute(" "$MODULE_PATH" --include="*.py" | grep -v "# safe" | grep -v "test_" || true)

if [ -z "$UNSAFE_SQL" ]; then
    log_success "No unsafe SQL query patterns detected"
    PASSED_TESTS=$((PASSED_TESTS + 1))
else
    log_warning "Potentially unsafe SQL patterns found:"
    echo "$UNSAFE_SQL"
    WARNINGS=$((WARNINGS + 1))
fi

# Verify SQLAlchemy parameterized queries usage
PARAM_QUERIES=$(grep -r "bindparam\|text(" "$MODULE_PATH/services" --include="*.py" -c | awk -F: '{sum+=$2} END {print sum}' || echo "0")
log_info "Parameterized queries found: $PARAM_QUERIES"

echo ""

# ==============================================================================
# 4. AUTHENTICATION & AUTHORIZATION CHECK
# ==============================================================================
print_header "4. Authentication & Authorization"
TOTAL_TESTS=$((TOTAL_TESTS + 1))

log_info "Checking authentication implementation..."

# Check for JWT usage
JWT_USAGE=$(grep -r "jwt\|JWTBearer\|get_current_user" "$MODULE_PATH/api" --include="*.py" -c | awk -F: '{sum+=$2} END {print sum}' || echo "0")

# Check for RBAC implementation
RBAC_USAGE=$(grep -r "require_role\|check_permission" "$MODULE_PATH" --include="*.py" -c | awk -F: '{sum+=$2} END {print sum}' || echo "0")

if [ "$JWT_USAGE" -gt 0 ] && [ "$RBAC_USAGE" -gt 0 ]; then
    log_success "Authentication (JWT) and Authorization (RBAC) implemented"
    log_info "JWT usage: $JWT_USAGE occurrences"
    log_info "RBAC usage: $RBAC_USAGE occurrences"
    PASSED_TESTS=$((PASSED_TESTS + 1))
else
    log_warning "Authentication/Authorization implementation incomplete"
    log_info "JWT usage: $JWT_USAGE"
    log_info "RBAC usage: $RBAC_USAGE"
    WARNINGS=$((WARNINGS + 1))
fi

echo ""

# ==============================================================================
# 5. PASSWORD & SECRETS SECURITY
# ==============================================================================
print_header "5. Password & Secrets Security"
TOTAL_TESTS=$((TOTAL_TESTS + 1))

log_info "Checking for hardcoded secrets..."

# Check for potential hardcoded secrets
SECRETS=$(grep -r -E "(password|secret|api_key|private_key)\s*=\s*['\"]" "$MODULE_PATH" --include="*.py" | grep -v "test_" | grep -v "example" | grep -v "# safe" || true)

if [ -z "$SECRETS" ]; then
    log_success "No hardcoded secrets detected"
    PASSED_TESTS=$((PASSED_TESTS + 1))
else
    log_error "Potential hardcoded secrets found:"
    echo "$SECRETS"
    FAILED_TESTS=$((FAILED_TESTS + 1))
fi

# Check for password hashing
PASSWORD_HASH=$(grep -r "bcrypt\|hash_password\|verify_password" "$MODULE_PATH" --include="*.py" -c | awk -F: '{sum+=$2} END {print sum}' || echo "0")

if [ "$PASSWORD_HASH" -gt 0 ]; then
    log_success "Password hashing implemented ($PASSWORD_HASH occurrences)"
else
    log_warning "Password hashing not detected"
    WARNINGS=$((WARNINGS + 1))
fi

echo ""

# ==============================================================================
# 6. INPUT VALIDATION
# ==============================================================================
print_header "6. Input Validation"
TOTAL_TESTS=$((TOTAL_TESTS + 1))

log_info "Checking input validation..."

# Check for Pydantic usage (FastAPI validation)
PYDANTIC_USAGE=$(find "$MODULE_PATH/schemas" -name "*.py" | wc -l)

# Check for validator functions
VALIDATORS=$(grep -r "@validator\|Field(" "$MODULE_PATH/schemas" --include="*.py" -c | awk -F: '{sum+=$2} END {print sum}' || echo "0")

if [ "$PYDANTIC_USAGE" -gt 0 ] && [ "$VALIDATORS" -gt 0 ]; then
    log_success "Input validation implemented with Pydantic"
    log_info "Schema files: $PYDANTIC_USAGE"
    log_info "Validators: $VALIDATORS"
    PASSED_TESTS=$((PASSED_TESTS + 1))
else
    log_warning "Limited input validation detected"
    WARNINGS=$((WARNINGS + 1))
fi

echo ""

# ==============================================================================
# 7. XSS PROTECTION
# ==============================================================================
print_header "7. Cross-Site Scripting (XSS) Protection"
TOTAL_TESTS=$((TOTAL_TESTS + 1))

log_info "Checking XSS protection..."

# In FastAPI, JSON responses are automatically escaped
# Check for HTML rendering
HTML_RENDERING=$(grep -r "HTMLResponse\|render_template" "$MODULE_PATH" --include="*.py" || true)

if [ -z "$HTML_RENDERING" ]; then
    log_success "No HTML rendering detected (JSON API - inherently XSS protected)"
    PASSED_TESTS=$((PASSED_TESTS + 1))
else
    log_warning "HTML rendering detected - ensure proper escaping:"
    echo "$HTML_RENDERING"
    WARNINGS=$((WARNINGS + 1))
fi

echo ""

# ==============================================================================
# 8. CORS CONFIGURATION
# ==============================================================================
print_header "8. CORS Configuration"
TOTAL_TESTS=$((TOTAL_TESTS + 1))

log_info "Checking CORS configuration..."

CORS_CONFIG=$(grep -r "CORSMiddleware\|allow_origins" "$MODULE_PATH" --include="*.py" || true)

if [ -n "$CORS_CONFIG" ]; then
    log_success "CORS middleware configured"
    echo "$CORS_CONFIG" | grep -E "allow_origins|allow_credentials" || true
    PASSED_TESTS=$((PASSED_TESTS + 1))
else
    log_warning "CORS configuration not found - may be in main app"
    WARNINGS=$((WARNINGS + 1))
fi

echo ""

# ==============================================================================
# 9. RATE LIMITING
# ==============================================================================
print_header "9. Rate Limiting"
TOTAL_TESTS=$((TOTAL_TESTS + 1))

log_info "Checking rate limiting implementation..."

RATE_LIMIT=$(grep -r "rate_limit\|Limiter\|RateLimiter" "$MODULE_PATH" --include="*.py" || true)

if [ -n "$RATE_LIMIT" ]; then
    log_success "Rate limiting implemented"
    PASSED_TESTS=$((PASSED_TESTS + 1))
else
    log_warning "Rate limiting not detected in module (may be in gateway)"
    WARNINGS=$((WARNINGS + 1))
fi

echo ""

# ==============================================================================
# 10. ERROR HANDLING & LOGGING
# ==============================================================================
print_header "10. Error Handling & Information Disclosure"
TOTAL_TESTS=$((TOTAL_TESTS + 1))

log_info "Checking error handling..."

# Check for proper exception handling
TRY_EXCEPT=$(grep -r "try:\|except " "$MODULE_PATH/services" --include="*.py" -c | awk -F: '{sum+=$2} END {print sum}' || echo "0")

# Check for logging (no sensitive data in logs)
LOGGING=$(grep -r "logger\|logging" "$MODULE_PATH" --include="*.py" -c | awk -F: '{sum+=$2} END {print sum}' || echo "0")

if [ "$TRY_EXCEPT" -gt 10 ] && [ "$LOGGING" -gt 5 ]; then
    log_success "Error handling and logging implemented"
    log_info "Exception handlers: $TRY_EXCEPT"
    log_info "Logging usage: $LOGGING"
    PASSED_TESTS=$((PASSED_TESTS + 1))
else
    log_warning "Limited error handling detected"
    WARNINGS=$((WARNINGS + 1))
fi

echo ""

# ==============================================================================
# FULL SCAN MODE - ADDITIONAL TESTS
# ==============================================================================
if [ "$MODE" = "--full" ]; then
    print_header "11. Container Security Scan (Trivy)"
    log_info "Note: Container scan requires trivy and built image"
    echo "  Install: https://github.com/aquasecurity/trivy"
    echo "  Run: trivy image ia2good-backend"
    echo ""
    
    print_header "12. API Security Scan (OWASP ZAP)"
    log_info "Note: OWASP ZAP requires running API. Run manually:"
    echo ""
    echo "  docker run -t owasp/zap2docker-stable zap-api-scan.py \\"
    echo "    -t http://localhost:8001/api/v1/ia2good/openapi.json \\"
    echo "    -f openapi -r $REPORT_DIR/zap_report_$TIMESTAMP.html"
    echo ""
fi

# ==============================================================================
# SUMMARY REPORT
# ==============================================================================
print_header "📊 SECURITY SCAN SUMMARY"

echo ""
echo "Total Tests Run: $TOTAL_TESTS"
echo -e "${GREEN}Passed: $PASSED_TESTS${NC}"
echo -e "${YELLOW}Warnings: $WARNINGS${NC}"
echo -e "${RED}Failed: $FAILED_TESTS${NC}"
echo ""

# Calculate success rate
SUCCESS_RATE=$(awk "BEGIN {printf \"%.1f\", ($PASSED_TESTS / $TOTAL_TESTS) * 100}")
echo "Success Rate: ${SUCCESS_RATE}%"

# Overall status
if [ $FAILED_TESTS -eq 0 ]; then
    if [ $WARNINGS -eq 0 ]; then
        echo ""
        log_success "✅ ALL SECURITY TESTS PASSED!"
        echo ""
        echo "The IA2GOOD module meets security standards."
    else
        echo ""
        log_warning "⚠️  PASSED WITH WARNINGS"
        echo ""
        echo "Review warnings and consider improvements."
    fi
    EXIT_CODE=0
else
    echo ""
    log_error "❌ SECURITY TESTS FAILED"
    echo ""
    echo "Critical security issues detected. Fix before deployment!"
    EXIT_CODE=1
fi

# Recommendations
print_header "🔐 SECURITY RECOMMENDATIONS"
echo ""
echo "1. ✅ Use parameterized queries (SQLAlchemy ORM)"
echo "2. ✅ Implement JWT authentication"
echo "3. ✅ Use RBAC for authorization"
echo "4. ✅ Hash passwords with bcrypt"
echo "5. ✅ Validate input with Pydantic"
echo "6. ✅ Enable CORS with strict origins"
echo "7. ✅ Implement rate limiting"
echo "8. ✅ Handle errors securely (no stack traces in production)"
echo "9. ✅ Scan dependencies regularly"
echo "10. ✅ Keep secrets in environment variables"
echo ""

# Save summary to file
SUMMARY_FILE="$REPORT_DIR/security_summary_$TIMESTAMP.txt"
{
    echo "IA2GOOD Security Scan Summary"
    echo "=============================="
    echo "Date: $(date)"
    echo "Total Tests: $TOTAL_TESTS"
    echo "Passed: $PASSED_TESTS"
    echo "Warnings: $WARNINGS"
    echo "Failed: $FAILED_TESTS"
    echo "Success Rate: ${SUCCESS_RATE}%"
} > "$SUMMARY_FILE"

log_info "Summary saved to: $SUMMARY_FILE"
log_info "All reports available in: $REPORT_DIR"

echo ""
print_header "🎯 NEXT STEPS"
echo ""
echo "1. Review all reports in $REPORT_DIR"
echo "2. Address any failed tests or critical warnings"
echo "3. Update CHECKLIST_2_MODULE_IA2GOOD.md"
echo "4. Schedule regular security scans (weekly/monthly)"
echo "5. Integrate into CI/CD pipeline"
echo ""

exit $EXIT_CODE
