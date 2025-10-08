#!/bin/bash
# Security Audit Script for IA2GOOD Platform
# Performs automated security checks on the codebase

set -e

echo "🔒 IA2GOOD Platform Security Audit"
echo "=================================="
echo ""

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Create security report directory
REPORT_DIR="security/reports"
mkdir -p "$REPORT_DIR"
TIMESTAMP=$(date +%Y%m%d_%H%M%S)
REPORT_FILE="$REPORT_DIR/security_audit_$TIMESTAMP.txt"

echo "Report will be saved to: $REPORT_FILE"
echo "" | tee "$REPORT_FILE"

# 1. Check for hardcoded secrets
echo "1️⃣  Checking for hardcoded secrets..." | tee -a "$REPORT_FILE"
if command -v gitleaks &> /dev/null; then
    gitleaks detect --source . --report-path "$REPORT_DIR/gitleaks_$TIMESTAMP.json" || true
    echo -e "${GREEN}✓ Gitleaks scan complete${NC}" | tee -a "$REPORT_FILE"
else
    echo -e "${YELLOW}⚠ gitleaks not installed, skipping secret detection${NC}" | tee -a "$REPORT_FILE"
    echo "Install: https://github.com/gitleaks/gitleaks" | tee -a "$REPORT_FILE"
fi
echo "" | tee -a "$REPORT_FILE"

# 2. Python security check with Bandit
echo "2️⃣  Running Bandit (Python security linter)..." | tee -a "$REPORT_FILE"
if command -v bandit &> /dev/null; then
    find . -name "*.py" -not -path "./venv/*" -not -path "./.venv/*" -not -path "./node_modules/*" | \
        xargs bandit -f txt -o "$REPORT_DIR/bandit_$TIMESTAMP.txt" || true
    echo -e "${GREEN}✓ Bandit scan complete${NC}" | tee -a "$REPORT_FILE"
    
    # Show summary
    if [ -f "$REPORT_DIR/bandit_$TIMESTAMP.txt" ]; then
        echo "Bandit Summary:" | tee -a "$REPORT_FILE"
        grep -A 5 "Total issues" "$REPORT_DIR/bandit_$TIMESTAMP.txt" | tee -a "$REPORT_FILE"
    fi
else
    echo -e "${YELLOW}⚠ bandit not installed${NC}" | tee -a "$REPORT_FILE"
    echo "Install: pip install bandit" | tee -a "$REPORT_FILE"
fi
echo "" | tee -a "$REPORT_FILE"

# 3. Dependency vulnerability check
echo "3️⃣  Checking Python dependencies for vulnerabilities..." | tee -a "$REPORT_FILE"
if command -v safety &> /dev/null; then
    find . -name "requirements*.txt" | while read req_file; do
        echo "Checking $req_file..." | tee -a "$REPORT_FILE"
        safety check -r "$req_file" --output text > "$REPORT_DIR/safety_$(basename $req_file)_$TIMESTAMP.txt" 2>&1 || true
    done
    echo -e "${GREEN}✓ Safety check complete${NC}" | tee -a "$REPORT_FILE"
else
    echo -e "${YELLOW}⚠ safety not installed${NC}" | tee -a "$REPORT_FILE"
    echo "Install: pip install safety" | tee -a "$REPORT_FILE"
fi
echo "" | tee -a "$REPORT_FILE"

# 4. Check for SQL injection vulnerabilities
echo "4️⃣  Checking for SQL injection patterns..." | tee -a "$REPORT_FILE"
SQL_PATTERNS=(
    "execute.*%.*s"
    "execute.*format"
    "execute.*\+"
)

SQL_ISSUES=0
for pattern in "${SQL_PATTERNS[@]}"; do
    results=$(grep -rn --include="*.py" -E "$pattern" microservices/ 2>/dev/null || true)
    if [ -n "$results" ]; then
        echo -e "${RED}⚠ Potential SQL injection:${NC}" | tee -a "$REPORT_FILE"
        echo "$results" | tee -a "$REPORT_FILE"
        ((SQL_ISSUES++))
    fi
done

if [ $SQL_ISSUES -eq 0 ]; then
    echo -e "${GREEN}✓ No obvious SQL injection patterns found${NC}" | tee -a "$REPORT_FILE"
fi
echo "" | tee -a "$REPORT_FILE"

# 5. Check authentication and authorization
echo "5️⃣  Checking authentication patterns..." | tee -a "$REPORT_FILE"

# Check for JWT secret key usage
JWT_FILES=$(grep -rl "SECRET_KEY\|JWT" --include="*.py" microservices/ 2>/dev/null || true)
if [ -n "$JWT_FILES" ]; then
    echo "Files using JWT authentication:" | tee -a "$REPORT_FILE"
    echo "$JWT_FILES" | tee -a "$REPORT_FILE"
    echo -e "${GREEN}✓ JWT authentication found${NC}" | tee -a "$REPORT_FILE"
fi
echo "" | tee -a "$REPORT_FILE"

# 6. Check for exposed sensitive files
echo "6️⃣  Checking for exposed sensitive files..." | tee -a "$REPORT_FILE"
SENSITIVE_FILES=(
    ".env"
    "secrets.json"
    "*.pem"
    "*.key"
    "id_rsa"
)

EXPOSED=0
for file_pattern in "${SENSITIVE_FILES[@]}"; do
    found=$(find . -name "$file_pattern" -not -path "./node_modules/*" -not -path "./.git/*" 2>/dev/null || true)
    if [ -n "$found" ]; then
        echo -e "${YELLOW}⚠ Found sensitive file: $found${NC}" | tee -a "$REPORT_FILE"
        # Check if in .gitignore
        if grep -q "$file_pattern" .gitignore 2>/dev/null; then
            echo "  (Protected by .gitignore)" | tee -a "$REPORT_FILE"
        else
            echo -e "  ${RED}NOT in .gitignore!${NC}" | tee -a "$REPORT_FILE"
            ((EXPOSED++))
        fi
    fi
done

if [ $EXPOSED -eq 0 ]; then
    echo -e "${GREEN}✓ All sensitive files protected${NC}" | tee -a "$REPORT_FILE"
fi
echo "" | tee -a "$REPORT_FILE"

# 7. Check CORS configuration
echo "7️⃣  Checking CORS configuration..." | tee -a "$REPORT_FILE"
CORS_FILES=$(grep -rl "CORS\|CORSMiddleware" --include="*.py" microservices/ 2>/dev/null || true)
if [ -n "$CORS_FILES" ]; then
    echo "Files with CORS configuration:" | tee -a "$REPORT_FILE"
    echo "$CORS_FILES" | tee -a "$REPORT_FILE"
    
    # Check for overly permissive CORS
    PERMISSIVE=$(grep -rn "allow_origins.*\[.*\*.*\]" --include="*.py" microservices/ 2>/dev/null || true)
    if [ -n "$PERMISSIVE" ]; then
        echo -e "${YELLOW}⚠ Permissive CORS detected (allows all origins):${NC}" | tee -a "$REPORT_FILE"
        echo "$PERMISSIVE" | tee -a "$REPORT_FILE"
    else
        echo -e "${GREEN}✓ CORS properly configured${NC}" | tee -a "$REPORT_FILE"
    fi
fi
echo "" | tee -a "$REPORT_FILE"

# 8. Check for debug mode in production
echo "8️⃣  Checking for debug mode..." | tee -a "$REPORT_FILE"
DEBUG_PATTERNS=$(grep -rn "DEBUG.*=.*True" --include="*.py" microservices/ 2>/dev/null || true)
if [ -n "$DEBUG_PATTERNS" ]; then
    echo -e "${YELLOW}⚠ Debug mode found:${NC}" | tee -a "$REPORT_FILE"
    echo "$DEBUG_PATTERNS" | tee -a "$REPORT_FILE"
    echo "Ensure DEBUG is False in production!" | tee -a "$REPORT_FILE"
else
    echo -e "${GREEN}✓ No hardcoded debug mode found${NC}" | tee -a "$REPORT_FILE"
fi
echo "" | tee -a "$REPORT_FILE"

# Summary
echo "=================================="
echo "🎯 Security Audit Complete"
echo "=================================="
echo ""
echo "📄 Full report: $REPORT_FILE"
echo ""
echo "📋 Summary:"
echo "  - SQL Injection Issues: $SQL_ISSUES"
echo "  - Exposed Sensitive Files: $EXPOSED"
echo ""
echo "Next Steps:"
echo "  1. Review full report at $REPORT_FILE"
echo "  2. Check individual tool reports in $REPORT_DIR/"
echo "  3. Fix any HIGH severity issues immediately"
echo "  4. Plan remediation for MEDIUM severity issues"
echo ""

# Exit with error if critical issues found
if [ $SQL_ISSUES -gt 0 ] || [ $EXPOSED -gt 0 ]; then
    echo -e "${RED}⚠ Critical security issues found!${NC}"
    exit 1
else
    echo -e "${GREEN}✓ No critical issues detected${NC}"
fi
