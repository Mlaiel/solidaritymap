# End-to-End Testing

This directory contains end-to-end tests for cross-module workflows in the IA2GOOD platform.

## Test Coverage

- **Cross-Module Integration**: Tests workflows that span multiple modules (IA2GOOD, Guardian, EduVerify, MedCare)
- **Authentication**: Unified authentication across all modules
- **Notifications**: Centralized notification system
- **Search**: Global search functionality
- **Performance**: Response time and scalability tests

## Running Tests

```bash
# Install test dependencies
pip install -r requirements-test.txt

# Run all E2E tests
pytest tests/e2e/ -v

# Run specific test file
pytest tests/e2e/test_cross_module_workflows.py -v

# Run with coverage
pytest tests/e2e/ --cov=. --cov-report=html
```

## Test Requirements

- All microservices must be running (docker-compose up)
- Test database with seed data must be initialized
- Valid authentication credentials configured in `.env.test`

## Test Scenarios

### 1. MedCare → IA2GOOD Integration
- Emergency symptoms trigger case creation
- Automatic volunteer notification
- Case priority based on medical urgency

### 2. Guardian → MedCare Integration
- SOS alerts create emergency consultations
- Doctor notification and response
- Location-based emergency routing

### 3. EduVerify → MedCare Integration
- Post-diagnosis education recommendations
- Health content personalization
- Progress tracking across modules

### 4. Performance Tests
- P95 response time < 2 seconds
- Concurrent user handling
- Database query optimization
