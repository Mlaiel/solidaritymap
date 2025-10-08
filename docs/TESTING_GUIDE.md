# Testing and Security Guide

## 📋 Table of Contents
- [Unit Tests](#unit-tests)
- [Integration Tests](#integration-tests)
- [Load Testing](#load-testing)
- [Security Scanning](#security-scanning)
- [CI/CD Integration](#cicd-integration)

---

## 🧪 Unit Tests

### Setup
```bash
# Install test dependencies
pip install -r tests/requirements-test.txt

# Install pytest and coverage
pip install pytest pytest-cov pytest-asyncio
```

### Running Tests
```bash
# Run all unit tests
pytest tests/shared_services/ -v

# Run with coverage
pytest tests/shared_services/ --cov=shared-services --cov-report=html

# Run specific test file
pytest tests/shared_services/test_jwt_handler.py -v

# Run with markers
pytest -m unit  # Only unit tests
pytest -m asyncio  # Only async tests
```

### Coverage Report
```bash
# Generate HTML coverage report
pytest --cov=shared-services --cov=microservices/shared --cov-report=html

# Open coverage report
open htmlcov/index.html  # macOS
xdg-open htmlcov/index.html  # Linux
start htmlcov/index.html  # Windows
```

### Test Structure
```
tests/
├── shared_services/
│   ├── conftest.py              # Shared fixtures
│   ├── test_jwt_handler.py      # 18 tests
│   ├── test_mfa_handler.py      # 14 tests
│   ├── test_rbac.py             # 21 tests
│   ├── test_file_storage.py     # 23 tests
│   ├── test_notifications.py    # 27 tests
│   ├── test_ai_orchestration.py # 23 tests
│   └── test_analytics.py        # 21 tests
└── requirements-test.txt
```

**Total: 147 unit tests**

---

## 🔗 Integration Tests

### Running Integration Tests
```bash
# Start required services
docker-compose up -d postgres redis minio

# Run integration tests
pytest tests/e2e/ -v

# Run specific workflow test
pytest tests/e2e/test_ia2good_workflows.py -v
```

---

## 🚀 Load Testing

### Option 1: K6 (Recommended)

#### Installation
```bash
# macOS
brew install k6

# Ubuntu/Debian
sudo gpg -k
sudo gpg --no-default-keyring --keyring /usr/share/keyrings/k6-archive-keyring.gpg --keyserver hkp://keyserver.ubuntu.com:80 --recv-keys C5AD17C747E3415A3642D57D77C6C491D6AC1D69
echo "deb [signed-by=/usr/share/keyrings/k6-archive-keyring.gpg] https://dl.k6.io/deb stable main" | sudo tee /etc/apt/sources.list.d/k6.list
sudo apt-get update
sudo apt-get install k6

# Windows
choco install k6
```

#### Running K6 Tests
```bash
# Basic load test
k6 run tests/load/k6-test.js

# Custom configuration
k6 run --vus 100 --duration 5m tests/load/k6-test.js

# With environment variable
k6 run --env API_URL=http://localhost:8000 tests/load/k6-test.js

# Generate HTML report
k6 run --out json=results.json tests/load/k6-test.js
```

### Option 2: Locust

#### Installation
```bash
pip install locust
```

#### Running Locust Tests
```bash
# Web UI mode (interactive)
locust -f tests/load/locustfile.py --host http://localhost:8000

# Then open http://localhost:8089 in browser

# Headless mode
locust -f tests/load/locustfile.py \
    --headless \
    --users 100 \
    --spawn-rate 10 \
    --run-time 5m \
    --host http://localhost:8000 \
    --html report.html
```

### Automated Performance Testing
```bash
# Run all performance tests
./scripts/performance_test.sh

# Custom API URL
API_URL=http://staging.ia2good.com ./scripts/performance_test.sh
```

### Performance Targets
- **Response time (p95)**: < 200ms
- **Error rate**: < 1%
- **Throughput**: > 100 req/s
- **Concurrent users**: 200+

---

## 🔒 Security Scanning

### Installation
```bash
# Install security tools
pip install -r requirements-dev.txt

# Install Trivy (container scanner)
# macOS
brew install aquasecurity/trivy/trivy

# Ubuntu/Debian
sudo apt-get install wget apt-transport-https gnupg lsb-release
wget -qO - https://aquasecurity.github.io/trivy-repo/deb/public.key | sudo apt-key add -
echo "deb https://aquasecurity.github.io/trivy-repo/deb $(lsb_release -sc) main" | sudo tee -a /etc/apt/sources.list.d/trivy.list
sudo apt-get update
sudo apt-get install trivy
```

### Running Security Scans

#### Bandit (Python Security Linter)
```bash
# Scan all Python code
bandit -r shared-services/ microservices/ -f json -o security/bandit-report.json

# Scan with config
bandit -r . -c .bandit

# Generate HTML report
bandit -r . -f html -o security/bandit-report.html
```

#### Safety (Dependency Scanner)
```bash
# Check for known vulnerabilities
safety check

# Generate JSON report
safety check --json --output security/safety-report.json

# Check specific requirements file
safety check -r requirements.txt
```

#### Trivy (Container Scanner)
```bash
# Scan filesystem
trivy fs .

# Scan Docker image
trivy image ia2good-backend:latest

# Generate report
trivy fs --format json --output security/trivy-report.json .
```

#### Semgrep (Static Analysis)
```bash
# Run with auto config
semgrep --config=auto .

# Run specific rulesets
semgrep --config=p/owasp-top-ten .
semgrep --config=p/security-audit .

# Generate report
semgrep --config=auto --json --output security/semgrep-report.json .
```

#### pip-audit (Package Auditing)
```bash
# Audit installed packages
pip-audit

# Audit requirements file
pip-audit -r requirements.txt

# Generate report
pip-audit --format json --output security/pip-audit-report.json
```

### Automated Security Scanning
```bash
# Run all security scans
python scripts/security_scan.py

# Reports will be generated in security/ directory
```

### Security Checklist
- [ ] No critical vulnerabilities in dependencies
- [ ] No hardcoded secrets in code
- [ ] All inputs validated and sanitized
- [ ] SQL injection prevention (parameterized queries)
- [ ] XSS prevention (output encoding)
- [ ] CSRF protection enabled
- [ ] Rate limiting implemented
- [ ] Authentication properly implemented
- [ ] Authorization checks on all endpoints
- [ ] Sensitive data encrypted at rest and in transit

---

## 🔄 CI/CD Integration

### GitHub Actions

The tests and security scans are automatically run in CI/CD:

```yaml
# .github/workflows/ci-backend.yml
- name: Run unit tests
  run: pytest tests/shared_services/ --cov --cov-report=xml

- name: Run security scans
  run: |
    bandit -r shared-services/ microservices/
    safety check
    
- name: Upload coverage
  uses: codecov/codecov-action@v3
```

### Pre-commit Hooks

Install pre-commit hooks:
```bash
# Install pre-commit
pip install pre-commit

# Install hooks
pre-commit install

# Run manually
pre-commit run --all-files
```

---

## 📊 Viewing Reports

### Coverage Report
```bash
# Generate and open HTML report
pytest --cov=shared-services --cov-report=html
open htmlcov/index.html
```

### Security Reports
All security reports are saved in `security/` directory:
- `bandit-report.json` - Python security issues
- `safety-report.json` - Dependency vulnerabilities
- `trivy-report.json` - Container/filesystem scan
- `semgrep-report.json` - Static analysis findings
- `pip-audit-report.json` - Package audit results
- `scan-summary.json` - Summary of all scans

### Performance Reports
Performance test results are saved in `tests/load/results/`:
- `k6-report-{timestamp}.html` - K6 load test report
- `locust-report-{timestamp}.html` - Locust load test report
- `ab-health-{timestamp}.txt` - Apache Bench results

---

## 🎯 Quality Gates

### Coverage Requirements
- **Unit tests**: > 90% code coverage
- **Critical paths**: 100% coverage
- **Shared services**: > 95% coverage

### Performance Requirements
- **Response time (p95)**: < 200ms
- **Response time (p99)**: < 500ms
- **Error rate**: < 1%
- **Availability**: > 99.9%

### Security Requirements
- **Critical vulnerabilities**: 0
- **High vulnerabilities**: < 5
- **Dependency updates**: Monthly
- **Security patches**: Within 24h

---

## 🛠️ Troubleshooting

### Tests Failing
```bash
# Clear pytest cache
pytest --cache-clear

# Run with verbose output
pytest -vv

# Show print statements
pytest -s

# Run specific test
pytest tests/shared_services/test_jwt_handler.py::TestJWTHandler::test_create_access_token -vv
```

### Coverage Not Generated
```bash
# Install coverage plugin
pip install pytest-cov

# Specify source
pytest --cov=shared-services --cov=microservices/shared
```

### Load Tests Timing Out
```bash
# Increase timeout in k6
k6 run --http-timeout 30s tests/load/k6-test.js

# Reduce load in Locust
locust --users 50 --spawn-rate 5
```

---

## 📚 Additional Resources

- [Pytest Documentation](https://docs.pytest.org/)
- [K6 Documentation](https://k6.io/docs/)
- [Locust Documentation](https://docs.locust.io/)
- [Bandit Documentation](https://bandit.readthedocs.io/)
- [OWASP Testing Guide](https://owasp.org/www-project-web-security-testing-guide/)
