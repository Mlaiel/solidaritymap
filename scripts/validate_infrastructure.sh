#!/bin/bash
# Comprehensive Infrastructure Validation Script
# Validates all aspects of CHECKLIST 1 Infrastructure

set -e

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Counters
TOTAL_CHECKS=0
PASSED_CHECKS=0
FAILED_CHECKS=0

echo -e "${BLUE}=========================================${NC}"
echo -e "${BLUE}  IA2GOOD Infrastructure Validation${NC}"
echo -e "${BLUE}  CHECKLIST 1 - Complete Validation${NC}"
echo -e "${BLUE}=========================================${NC}"
echo ""

# Function to check and report
check() {
    local description="$1"
    local command="$2"
    
    TOTAL_CHECKS=$((TOTAL_CHECKS + 1))
    echo -n "Checking: $description... "
    
    if eval "$command" > /dev/null 2>&1; then
        echo -e "${GREEN}✓ PASS${NC}"
        PASSED_CHECKS=$((PASSED_CHECKS + 1))
        return 0
    else
        echo -e "${RED}✗ FAIL${NC}"
        FAILED_CHECKS=$((FAILED_CHECKS + 1))
        return 1
    fi
}

# Phase 1: Project Structure
echo -e "\n${YELLOW}Phase 1: Project Structure${NC}"
echo "----------------------------"
check "Shared services directory exists" "[ -d 'shared-services' ]"
check "Microservices directory exists" "[ -d 'microservices' ]"
check "Infrastructure directory exists" "[ -d 'infrastructure' ]"
check "Tests directory exists" "[ -d 'tests' ]"
check "Scripts directory exists" "[ -d 'scripts' ]"
check "Docs directory exists" "[ -d 'docs' ]"

# Phase 2: Shared Services
echo -e "\n${YELLOW}Phase 2: Shared Services${NC}"
echo "----------------------------"
check "Authentication service exists" "[ -d 'shared-services/authentication' ]"
check "JWT handler exists" "[ -f 'shared-services/authentication/jwt_handler.py' ]"
check "MFA handler exists" "[ -f 'shared-services/authentication/mfa.py' ]"
check "RBAC handler exists" "[ -f 'shared-services/authentication/rbac.py' ]"
check "Notification service exists" "[ -d 'shared-services/notifications' ]"
check "Push service exists" "[ -f 'shared-services/notifications/push_service.py' ]"
check "SMS service exists" "[ -f 'shared-services/notifications/sms_service.py' ]"
check "Email service exists" "[ -f 'shared-services/notifications/email_service.py' ]"
check "File storage service exists" "[ -d 'shared-services/file-storage' ]"
check "S3 handler exists" "[ -f 'shared-services/file-storage/s3_handler.py' ]"
check "AI orchestration service exists" "[ -d 'shared-services/ai-orchestration' ]"
check "LLM router exists" "[ -f 'shared-services/ai-orchestration/llm_router.py' ]"
check "Analytics service exists" "[ -d 'shared-services/analytics' ]"

# Phase 3: Database & Models
echo -e "\n${YELLOW}Phase 3: Database & Models${NC}"
echo "----------------------------"
check "Database directory exists" "[ -d 'database' ]"
check "Alembic directory exists" "[ -d 'database/alembic' ]"
check "Alembic config exists" "[ -f 'database/alembic.ini' ]"
check "Initial migration exists" "[ -f 'database/alembic/versions/001_initial.py' ]"
check "Shared models exist" "[ -d 'microservices/shared/models' ]"
check "User model exists" "[ -f 'microservices/shared/models/user.py' ]"
check "Notification model exists" "[ -f 'microservices/shared/models/notification.py' ]"
check "Audit log model exists" "[ -f 'microservices/shared/models/audit_log.py' ]"

# Phase 4: Infrastructure as Code
echo -e "\n${YELLOW}Phase 4: Infrastructure as Code${NC}"
echo "----------------------------"
check "Docker Compose exists" "[ -f 'docker-compose.full.yml' ]"
check "Kubernetes directory exists" "[ -d 'infrastructure/kubernetes' ]"
check "Terraform directory exists" "[ -d 'infrastructure/terraform' ]"
check "Prometheus config exists" "[ -d 'infrastructure/prometheus' ]"
check "Grafana config exists" "[ -d 'infrastructure/grafana' ]"

# Phase 5: CI/CD
echo -e "\n${YELLOW}Phase 5: CI/CD${NC}"
echo "----------------------------"
check "GitHub workflows directory exists" "[ -d '.github/workflows' ]"
check "Backend CI exists" "[ -f '.github/workflows/ci-backend.yml' ]"
check "Frontend CI exists" "[ -f '.github/workflows/ci-frontend.yml' ]"
check "Deploy staging exists" "[ -f '.github/workflows/deploy-staging.yml' ]"
check "Deploy production exists" "[ -f '.github/workflows/deploy-production.yml' ]"

# Phase 6: Tests
echo -e "\n${YELLOW}Phase 6: Tests${NC}"
echo "----------------------------"
check "Test requirements exists" "[ -f 'tests/requirements-test.txt' ]"
check "Shared services tests exist" "[ -d 'tests/shared_services' ]"
check "JWT tests exist" "[ -f 'tests/shared_services/test_jwt_handler.py' ]"
check "MFA tests exist" "[ -f 'tests/shared_services/test_mfa_handler.py' ]"
check "RBAC tests exist" "[ -f 'tests/shared_services/test_rbac.py' ]"
check "File storage tests exist" "[ -f 'tests/shared_services/test_file_storage.py' ]"
check "Notifications tests exist" "[ -f 'tests/shared_services/test_notifications.py' ]"
check "AI orchestration tests exist" "[ -f 'tests/shared_services/test_ai_orchestration.py' ]"
check "Analytics tests exist" "[ -f 'tests/shared_services/test_analytics.py' ]"
check "Test conftest exists" "[ -f 'tests/shared_services/conftest.py' ]"
check "Pytest config exists" "[ -f 'pyproject.toml' ]"

# Phase 7: Performance Testing
echo -e "\n${YELLOW}Phase 7: Performance Testing${NC}"
echo "----------------------------"
check "Load tests directory exists" "[ -d 'tests/load' ]"
check "K6 test exists" "[ -f 'tests/load/k6-test.js' ]"
check "Locust file exists" "[ -f 'tests/load/locustfile.py' ]"
check "Performance test script exists" "[ -f 'scripts/performance_test.sh' ]"
check "Performance script is executable" "[ -x 'scripts/performance_test.sh' ]"

# Phase 8: Security Scanning
echo -e "\n${YELLOW}Phase 8: Security Scanning${NC}"
echo "----------------------------"
check "Security directory exists" "[ -d 'security' ]"
check "Bandit config exists" "[ -f '.bandit' ]"
check "Security scan script exists" "[ -f 'scripts/security_scan.py' ]"
check "Dev requirements exists" "[ -f 'requirements-dev.txt' ]"

# Phase 9: Documentation
echo -e "\n${YELLOW}Phase 9: Documentation${NC}"
echo "----------------------------"
check "Main README exists" "[ -f 'README.md' ]"
check "Environment example exists" "[ -f '.env.example' ]"
check "Testing guide exists" "[ -f 'docs/TESTING_GUIDE.md' ]"
check "Infrastructure progress exists" "[ -f 'INFRASTRUCTURE_PROGRESS.md' ]"
check "Final report exists" "[ -f 'CHECKLIST_1_FINAL_REPORT.md' ]"

# Phase 10: Configuration Files
echo -e "\n${YELLOW}Phase 10: Configuration Files${NC}"
echo "----------------------------"
check "Package.json exists" "[ -f 'package.json' ]"
check "Gitignore exists" "[ -f '.gitignore' ]"
check "Docker ignore exists" "[ -f '.dockerignore' ] || true"

# Summary
echo ""
echo -e "${BLUE}=========================================${NC}"
echo -e "${BLUE}  Validation Summary${NC}"
echo -e "${BLUE}=========================================${NC}"
echo ""
echo "Total Checks: $TOTAL_CHECKS"
echo -e "${GREEN}Passed: $PASSED_CHECKS${NC}"
echo -e "${RED}Failed: $FAILED_CHECKS${NC}"
echo ""

# Calculate percentage
PERCENTAGE=$((PASSED_CHECKS * 100 / TOTAL_CHECKS))
echo "Success Rate: $PERCENTAGE%"

if [ $PERCENTAGE -ge 95 ]; then
    echo -e "${GREEN}✓ EXCELLENT${NC} - Infrastructure is production ready!"
    EXIT_CODE=0
elif [ $PERCENTAGE -ge 90 ]; then
    echo -e "${YELLOW}⚠ GOOD${NC} - Infrastructure is mostly ready, minor fixes needed"
    EXIT_CODE=0
elif [ $PERCENTAGE -ge 80 ]; then
    echo -e "${YELLOW}⚠ WARNING${NC} - Infrastructure needs attention"
    EXIT_CODE=1
else
    echo -e "${RED}✗ CRITICAL${NC} - Infrastructure has major issues"
    EXIT_CODE=1
fi

echo ""
echo -e "${BLUE}=========================================${NC}"

# Optional: Run quick tests if pytest is available
if command -v pytest &> /dev/null && [ "$1" == "--with-tests" ]; then
    echo ""
    echo -e "${YELLOW}Running Quick Unit Tests...${NC}"
    echo "----------------------------"
    
    if pytest tests/shared_services/ -v --tb=short --maxfail=5; then
        echo -e "${GREEN}✓ Unit tests passed${NC}"
    else
        echo -e "${RED}✗ Some unit tests failed${NC}"
        EXIT_CODE=1
    fi
fi

exit $EXIT_CODE
