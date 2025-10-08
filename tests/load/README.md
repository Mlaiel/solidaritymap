# Load/Performance Testing for IA2GOOD Module

## Overview

This directory contains performance and load testing scripts for the IA2GOOD humanitarian platform. Tests simulate 100+ concurrent users to validate performance targets.

## Performance Targets

| Metric | Target | Critical |
|--------|--------|----------|
| API Latency (P95) | < 200ms | < 500ms |
| Matching Algorithm | < 50ms | < 100ms |
| Geolocation Query | < 30ms | < 80ms |
| AI Classification | < 2s (async) | < 5s |
| Error Rate | < 1% | < 5% |
| Throughput | > 1000 req/min | > 500 req/min |

## Installation

```bash
# Install locust for load testing
pip install locust

# Optional: Install for reporting
pip install matplotlib pandas
```

## Running Tests

### Basic Load Test (Web UI)
```bash
# Start Locust web interface
locust -f load_test.py --host=http://localhost:8001

# Open browser to http://localhost:8089
# Configure: 100 users, 10 users/second spawn rate
# Click "Start Swarming"
```

### Headless Mode (CI/CD)
```bash
# Run for 10 minutes with 100 users
locust -f load_test.py --host=http://localhost:8001 \
       --users 100 --spawn-rate 10 \
       --run-time 10m --headless

# Generate HTML report
locust -f load_test.py --host=http://localhost:8001 \
       --users 100 --spawn-rate 10 \
       --run-time 10m --headless \
       --html ia2good-performance-report.html \
       --csv ia2good-performance
```

### Test Specific User Scenarios
```bash
# Test only Reporter users
locust -f load_test.py IA2GOODReporterUser \
       --host=http://localhost:8001 --users 50

# Test only Volunteer users
locust -f load_test.py IA2GOODVolunteerUser \
       --host=http://localhost:8001 --users 50

# Test Analytics queries
locust -f load_test.py IA2GOODAnalyticsUser \
       --host=http://localhost:8001 --users 20
```

## Test Scenarios

### 1. IA2GOODReporterUser
Simulates users creating and tracking humanitarian cases:
- View cases list (weight: 5)
- Create new case (weight: 3)
- View case details (weight: 4)
- Search cases by geolocation (weight: 2)

**Focus**: Case creation throughput, geolocation performance

### 2. IA2GOODVolunteerUser
Simulates volunteers browsing and responding to cases:
- View volunteers directory (weight: 6)
- Get matching recommendations (weight: 4)
- View nearby volunteers (weight: 3)
- View my assignments (weight: 2)
- Toggle availability (weight: 1)

**Focus**: Matching algorithm performance, volunteer queries

### 3. IA2GOODAnalyticsUser
Simulates admin/analytics queries:
- Dashboard statistics (weight: 3)
- Impact metrics (weight: 2)
- Volunteer leaderboard (weight: 1)

**Focus**: Analytics query performance, aggregation speed

## Performance Metrics

### Automatic Validation

The test suite automatically validates:
- ✅ P95 latency < 200ms
- ✅ Geolocation queries < 30ms
- ✅ Matching calculations < 50ms
- ✅ Error rate < 1%

Results are printed at test completion:
```
📊 PERFORMANCE TEST RESULTS
====================================
Total Requests: 12543
Total Errors: 23
Error Rate: 0.18% ✅

Response Times:
  P50 (median): 45.23ms
  P95: 178.45ms ✅
  P99: 289.12ms
  Min: 12.34ms
  Max: 1234.56ms
  Avg: 67.89ms
====================================
✅ Performance targets met!
```

## Interpreting Results

### Good Performance
- P95 < 200ms
- Error rate < 1%
- No timeouts
- Stable throughput

### Warning Signs
- P95 200-500ms (⚠️ investigate)
- Error rate 1-5% (⚠️ check logs)
- Increasing latency over time
- Memory leaks

### Critical Issues
- P95 > 500ms (❌ optimization needed)
- Error rate > 5% (❌ stability issues)
- Database connection exhaustion
- Service crashes

## Troubleshooting

### High Latency
1. Check database query performance
2. Review N+1 query patterns
3. Add database indexes
4. Enable query caching
5. Optimize matching algorithm

### High Error Rate
1. Check authentication service
2. Review rate limiting settings
3. Check database connections
4. Review error logs
5. Validate input data

### Low Throughput
1. Increase database connection pool
2. Add read replicas
3. Enable caching (Redis)
4. Optimize slow endpoints
5. Scale horizontally

## Pre-requisites

Before running load tests:
1. ✅ Backend services running
2. ✅ Database seeded with test data
3. ✅ Redis/Celery workers running
4. ✅ Test users created
5. ✅ Rate limiting disabled/increased

```bash
# Start all services
docker-compose up -d

# Seed test data
python scripts/seed_test_data.py --module ia2good --count 1000

# Verify services
curl http://localhost:8001/health
```

## CI/CD Integration

### GitHub Actions Example
```yaml
name: Performance Tests
on:
  schedule:
    - cron: '0 2 * * *'  # Daily at 2 AM

jobs:
  load-test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      
      - name: Start services
        run: docker-compose up -d
      
      - name: Install Locust
        run: pip install locust
      
      - name: Run load tests
        run: |
          locust -f tests/load/load_test.py \
            --host=http://localhost:8001 \
            --users 100 --spawn-rate 10 \
            --run-time 10m --headless \
            --html performance-report.html
      
      - name: Upload report
        uses: actions/upload-artifact@v2
        with:
          name: performance-report
          path: performance-report.html
      
      - name: Check performance targets
        run: |
          # Parse results and fail if targets not met
          python scripts/validate_performance.py performance-report.html
```

## Advanced Usage

### Custom Test Duration
```bash
# Run for specific duration
locust -f load_test.py --run-time 1h
locust -f load_test.py --run-time 30m
locust -f load_test.py --run-time 300s
```

### Distributed Load Testing
```bash
# Master node
locust -f load_test.py --master

# Worker nodes (run on multiple machines)
locust -f load_test.py --worker --master-host=<master-ip>
```

### Custom Scenarios
```bash
# Gradual ramp-up
for users in 10 50 100 200 500; do
  echo "Testing with $users users..."
  locust -f load_test.py --users=$users \
         --run-time=5m --headless
done
```

## Monitoring During Tests

While tests are running, monitor:
1. **Application metrics** (Grafana/Prometheus)
2. **Database performance** (pg_stat_statements)
3. **System resources** (CPU, memory, disk I/O)
4. **Error logs** (application logs, database logs)
5. **Network latency** (between services)

## Performance Optimization Checklist

After identifying bottlenecks:
- [ ] Add database indexes
- [ ] Implement query result caching
- [ ] Optimize N+1 queries
- [ ] Enable database connection pooling
- [ ] Add CDN for static assets
- [ ] Implement API response caching
- [ ] Optimize matching algorithm
- [ ] Add read replicas for database
- [ ] Implement horizontal scaling
- [ ] Enable compression (gzip)

## Reporting

Generate comprehensive reports:
```bash
# Run with all report formats
locust -f load_test.py --host=http://localhost:8001 \
       --users 100 --spawn-rate 10 --run-time 10m --headless \
       --html report.html \
       --csv report \
       --print-stats \
       --only-summary
```

Output files:
- `report.html` - Visual dashboard
- `report_stats.csv` - Request statistics
- `report_failures.csv` - Failed requests
- `report_exceptions.csv` - Exceptions raised

## Next Steps

After performance testing:
1. ✅ Mark performance tests as complete in checklist
2. Document results in performance report
3. Create optimization tickets for bottlenecks
4. Set up continuous performance monitoring
5. Schedule regular load tests (weekly/monthly)

## Support

For issues or questions:
- Check application logs
- Review Locust documentation: https://docs.locust.io
- Contact DevOps team
- Create GitHub issue with performance report attached
