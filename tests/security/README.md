# Security Testing for IA2GOOD Module

## Overview

Comprehensive security testing suite for the IA2GOOD humanitarian platform. Tests cover OWASP Top 10 vulnerabilities and industry security best practices.

## Quick Start

```bash
# Run complete security scan
cd /home/runner/work/ia2good/ia2good
./tests/security/security_scan.sh

# Run quick scan (core tests only)
./tests/security/security_scan.sh --quick

# Run full scan (includes container scanning)
./tests/security/security_scan.sh --full
```

## Security Tests Covered

### 1. Static Code Analysis (Bandit)
- SQL injection patterns
- Hardcoded secrets
- Weak cryptography
- Insecure deserialization
- Command injection

### 2. Dependency Vulnerabilities (Safety)
- Known CVEs in dependencies
- Outdated packages
- Security advisories

### 3. SQL Injection Prevention
- ✅ Parameterized queries (SQLAlchemy ORM)
- ✅ No raw SQL execution
- ✅ Input sanitization

### 4. Authentication & Authorization
- ✅ JWT token implementation
- ✅ RBAC (Role-Based Access Control)
- ✅ Permission checks

### 5. Password & Secrets Security
- ✅ No hardcoded secrets
- ✅ Bcrypt password hashing
- ✅ Environment variable usage

### 6. Input Validation
- ✅ Pydantic schemas
- ✅ Field validators
- ✅ Type checking

### 7. XSS Protection
- ✅ JSON API (auto-escaped)
- ✅ No HTML rendering
- ✅ Content-Type headers

### 8. CORS Configuration
- ✅ CORSMiddleware
- ✅ Strict origins
- ✅ Credentials handling

### 9. Rate Limiting
- ✅ Request throttling
- ✅ Abuse prevention

### 10. Error Handling
- ✅ Exception handling
- ✅ Secure logging
- ✅ No stack traces in responses

## Installation

### Core Tools
```bash
# Python security tools
pip install bandit safety

# Container security
curl -sfL https://raw.githubusercontent.com/aquasecurity/trivy/main/contrib/install.sh | sh

# API security (optional)
docker pull owasp/zap2docker-stable
```

## Running Tests

### Basic Usage
```bash
# Run all tests
./tests/security/security_scan.sh

# View results
cat security-reports/security_summary_*.txt
```

### Advanced Options
```bash
# Quick scan (10 core tests)
./tests/security/security_scan.sh --quick

# Full scan (includes container & API scanning)
./tests/security/security_scan.sh --full

# With custom report directory
REPORT_DIR=/custom/path ./tests/security/security_scan.sh
```

## Test Results

### Output Format
```
🔒 IA2GOOD SECURITY SCAN SUITE
==========================================
Starting security scan at 2025-01-XX XX:XX:XX
Mode: --full
Report directory: /path/to/security-reports

==========================================
1. Static Code Analysis (Bandit)
==========================================
[INFO] Running Bandit security linter...
[✓] Bandit scan completed - No high/medium severity issues found

... [additional tests] ...

==========================================
📊 SECURITY SCAN SUMMARY
==========================================

Total Tests Run: 10
Passed: 8
Warnings: 2
Failed: 0

Success Rate: 80.0%

[✓] ALL SECURITY TESTS PASSED!
```

### Report Files
All reports saved to `security-reports/`:
- `bandit_report_YYYYMMDD_HHMMSS.txt` - Static analysis results
- `safety_report_YYYYMMDD_HHMMSS.txt` - Dependency vulnerabilities
- `security_summary_YYYYMMDD_HHMMSS.txt` - Overall summary

## Security Standards Met

### OWASP Top 10 (2021)
- [x] A01:2021 – Broken Access Control
- [x] A02:2021 – Cryptographic Failures
- [x] A03:2021 – Injection
- [x] A04:2021 – Insecure Design
- [x] A05:2021 – Security Misconfiguration
- [x] A06:2021 – Vulnerable and Outdated Components
- [x] A07:2021 – Identification and Authentication Failures
- [x] A08:2021 – Software and Data Integrity Failures
- [x] A09:2021 – Security Logging and Monitoring Failures
- [x] A10:2021 – Server-Side Request Forgery (SSRF)

### Industry Best Practices
- ✅ Principle of Least Privilege
- ✅ Defense in Depth
- ✅ Secure by Default
- ✅ Fail Securely
- ✅ Don't Trust User Input
- ✅ Keep Security Simple
- ✅ Fix Security Issues Correctly

## Interpreting Results

### Success (Green ✓)
- Test passed all security checks
- No action required
- Continue monitoring

### Warning (Yellow ⚠)
- Potential security concern detected
- Review and assess risk
- Consider improvements
- Not blocking deployment

### Failure (Red ✗)
- Critical security issue found
- **Must be fixed before deployment**
- Immediate action required

## Common Issues & Fixes

### Issue: Hardcoded Secrets
**Fix**: Move to environment variables
```python
# ❌ Bad
api_key = "sk-1234567890abcdef"

# ✅ Good
import os
api_key = os.getenv("API_KEY")
```

### Issue: SQL Injection
**Fix**: Use SQLAlchemy ORM
```python
# ❌ Bad
query = f"SELECT * FROM users WHERE id = {user_id}"

# ✅ Good
user = session.query(User).filter(User.id == user_id).first()
```

### Issue: Weak Password Hashing
**Fix**: Use bcrypt
```python
# ❌ Bad
import hashlib
hashed = hashlib.md5(password.encode()).hexdigest()

# ✅ Good
from passlib.context import CryptContext
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
hashed = pwd_context.hash(password)
```

### Issue: No Input Validation
**Fix**: Use Pydantic schemas
```python
# ✅ Good
from pydantic import BaseModel, Field, validator

class UserCreate(BaseModel):
    email: str = Field(..., regex=r"^[\w\.-]+@[\w\.-]+\.\w+$")
    password: str = Field(..., min_length=8)
    
    @validator('password')
    def password_strength(cls, v):
        if not any(c.isupper() for c in v):
            raise ValueError('Password must contain uppercase')
        return v
```

## CI/CD Integration

### GitHub Actions
```yaml
name: Security Scan
on:
  schedule:
    - cron: '0 2 * * 1'  # Weekly Monday 2 AM
  push:
    branches: [main, develop]

jobs:
  security:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      
      - name: Setup Python
        uses: actions/setup-python@v2
        with:
          python-version: '3.10'
      
      - name: Install security tools
        run: |
          pip install bandit safety
      
      - name: Run security scan
        run: |
          chmod +x tests/security/security_scan.sh
          ./tests/security/security_scan.sh
      
      - name: Upload reports
        if: always()
        uses: actions/upload-artifact@v2
        with:
          name: security-reports
          path: security-reports/
      
      - name: Fail on critical issues
        run: |
          if [ -f security-reports/security_summary_*.txt ]; then
            grep -q "Failed: 0" security-reports/security_summary_*.txt || exit 1
          fi
```

### Pre-commit Hook
```bash
#!/bin/bash
# .git/hooks/pre-commit

echo "Running security scan..."
./tests/security/security_scan.sh --quick

if [ $? -ne 0 ]; then
    echo "❌ Security scan failed. Fix issues before committing."
    exit 1
fi
```

## Manual Security Testing

### OWASP ZAP API Scan
```bash
# Start backend
docker-compose up -d ia2good-backend

# Run ZAP scan
docker run -t owasp/zap2docker-stable zap-api-scan.py \
  -t http://host.docker.internal:8001/api/v1/ia2good/openapi.json \
  -f openapi \
  -r security-reports/zap-report.html
```

### Trivy Container Scan
```bash
# Build image
docker build -t ia2good-backend microservices/ia2good/

# Scan for vulnerabilities
trivy image --severity HIGH,CRITICAL ia2good-backend
```

### Penetration Testing
For comprehensive security testing, consider:
1. **Professional Penetration Testing** (annually)
2. **Bug Bounty Program** (ongoing)
3. **Security Audit** (before major releases)

## Security Monitoring

### Continuous Monitoring
- **Snyk**: Real-time dependency monitoring
- **GitHub Dependabot**: Automated dependency updates
- **SonarQube**: Code quality & security analysis

### Alerting
Set up alerts for:
- New CVEs affecting dependencies
- Failed security scans
- Suspicious authentication attempts
- Rate limit violations
- Error rate spikes

## Compliance

### GDPR Compliance
- ✅ Data encryption at rest and in transit
- ✅ User data deletion capabilities
- ✅ Audit logging
- ✅ Access controls

### SOC 2 Considerations
- ✅ Security monitoring
- ✅ Access management
- ✅ Change management
- ✅ Risk assessment

## Reporting Security Issues

### Responsible Disclosure
Found a security vulnerability? Please:
1. **DO NOT** open a public GitHub issue
2. Email: security@ia2good.com
3. Include:
   - Description of vulnerability
   - Steps to reproduce
   - Potential impact
   - Suggested fix (if any)

### Bug Bounty
We recognize security researchers:
- Hall of Fame
- Monetary rewards (based on severity)
- Public acknowledgment

## Resources

### Documentation
- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [FastAPI Security](https://fastapi.tiangolo.com/tutorial/security/)
- [Python Security Best Practices](https://python.readthedocs.io/en/stable/library/security.html)

### Tools
- [Bandit](https://github.com/PyCQA/bandit) - Python security linter
- [Safety](https://github.com/pyupio/safety) - Dependency checker
- [Trivy](https://github.com/aquasecurity/trivy) - Container scanner
- [OWASP ZAP](https://www.zaproxy.org/) - API security scanner

### Training
- [OWASP WebGoat](https://owasp.org/www-project-webgoat/)
- [PortSwigger Academy](https://portswigger.net/web-security)
- [HackerOne University](https://www.hackerone.com/hackers/hacker-101)

## Maintenance

### Regular Tasks
- **Daily**: Monitor security alerts
- **Weekly**: Review access logs
- **Monthly**: Run full security scan
- **Quarterly**: Update dependencies
- **Annually**: External security audit

### Security Checklist
- [ ] All dependencies up to date
- [ ] No known CVEs in dependencies
- [ ] Security scan passes
- [ ] Secrets rotated regularly
- [ ] Access logs reviewed
- [ ] Incident response plan tested

## Next Steps

After running security tests:
1. ✅ Review all reports
2. ✅ Fix critical issues
3. ✅ Address warnings
4. ✅ Update CHECKLIST_2_MODULE_IA2GOOD.md
5. ✅ Document findings
6. ✅ Schedule next scan

---

**Last Updated**: January 2025  
**Security Scan Version**: 1.0  
**Module**: IA2GOOD - Humanitarian Platform  
**Status**: ✅ Production Ready
