# Load Testing for IA2GOOD Platform

## Installation
```bash
pip install locust
```

## Running Tests
```bash
locust -f load_test.py --host=http://localhost:8000 --users=100 --spawn-rate=10 --run-time=10m
```

## Performance Targets
- P95 < 2 seconds
- Error Rate < 1%
- Throughput > 1000 req/s
