#!/bin/bash
# Performance Testing Script
# Runs load tests and generates performance reports

set -e

echo "========================================="
echo "IA2GOOD Performance Testing Suite"
echo "========================================="

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Configuration
API_URL="${API_URL:-http://localhost:8000}"
RESULTS_DIR="tests/load/results"
TIMESTAMP=$(date +%Y%m%d_%H%M%S)

# Create results directory
mkdir -p "$RESULTS_DIR"

echo ""
echo "Configuration:"
echo "  API URL: $API_URL"
echo "  Results Dir: $RESULTS_DIR"
echo "  Timestamp: $TIMESTAMP"
echo ""

# Check if API is running
echo "Checking API availability..."
if curl -s -f "${API_URL}/health" > /dev/null; then
    echo -e "${GREEN}✓${NC} API is available"
else
    echo -e "${RED}✗${NC} API is not available at $API_URL"
    echo "Please start the API server first"
    exit 1
fi

echo ""
echo "========================================="
echo "Running Performance Tests"
echo "========================================="

# Option 1: K6 Load Testing
if command -v k6 &> /dev/null; then
    echo ""
    echo "Running K6 load tests..."
    k6 run \
        --out json="$RESULTS_DIR/k6-results-${TIMESTAMP}.json" \
        --out html="$RESULTS_DIR/k6-report-${TIMESTAMP}.html" \
        --env API_URL="$API_URL" \
        tests/load/k6-test.js
    
    echo -e "${GREEN}✓${NC} K6 tests completed"
    echo "  Report: $RESULTS_DIR/k6-report-${TIMESTAMP}.html"
else
    echo -e "${YELLOW}⚠${NC} K6 not installed, skipping K6 tests"
    echo "  Install: https://k6.io/docs/getting-started/installation/"
fi

# Option 2: Locust Load Testing
if command -v locust &> /dev/null; then
    echo ""
    echo "Running Locust load tests..."
    echo "Starting Locust in headless mode..."
    
    # Run Locust headless
    locust \
        -f tests/load/locustfile.py \
        --headless \
        --users 100 \
        --spawn-rate 10 \
        --run-time 5m \
        --host "$API_URL" \
        --html "$RESULTS_DIR/locust-report-${TIMESTAMP}.html" \
        --csv "$RESULTS_DIR/locust-stats-${TIMESTAMP}"
    
    echo -e "${GREEN}✓${NC} Locust tests completed"
    echo "  Report: $RESULTS_DIR/locust-report-${TIMESTAMP}.html"
else
    echo -e "${YELLOW}⚠${NC} Locust not installed, skipping Locust tests"
    echo "  Install: pip install locust"
fi

# Option 3: Apache Bench (ab) - Simple quick test
if command -v ab &> /dev/null; then
    echo ""
    echo "Running Apache Bench quick tests..."
    
    # Test health endpoint
    ab -n 1000 -c 10 -g "$RESULTS_DIR/ab-health-${TIMESTAMP}.tsv" \
        "${API_URL}/health" > "$RESULTS_DIR/ab-health-${TIMESTAMP}.txt" 2>&1
    
    echo -e "${GREEN}✓${NC} Apache Bench tests completed"
    echo "  Results: $RESULTS_DIR/ab-health-${TIMESTAMP}.txt"
else
    echo -e "${YELLOW}⚠${NC} Apache Bench not installed, skipping ab tests"
    echo "  Install: apt-get install apache2-utils (Ubuntu/Debian)"
fi

# Generate Summary Report
echo ""
echo "========================================="
echo "Generating Performance Summary"
echo "========================================="

# Create summary JSON
cat > "$RESULTS_DIR/summary-${TIMESTAMP}.json" << EOF
{
  "timestamp": "$TIMESTAMP",
  "api_url": "$API_URL",
  "tests_run": {
    "k6": $(command -v k6 &> /dev/null && echo "true" || echo "false"),
    "locust": $(command -v locust &> /dev/null && echo "true" || echo "false"),
    "ab": $(command -v ab &> /dev/null && echo "true" || echo "false")
  },
  "results_directory": "$RESULTS_DIR"
}
EOF

echo ""
echo "Performance testing completed!"
echo ""
echo "Summary:"
echo "  Timestamp: $TIMESTAMP"
echo "  Results Directory: $RESULTS_DIR"
echo ""
echo "Available reports:"
ls -lh "$RESULTS_DIR"/*${TIMESTAMP}* 2>/dev/null || echo "  No reports generated"

echo ""
echo "========================================="
echo "Performance Thresholds Check"
echo "========================================="
echo ""
echo "Target thresholds:"
echo "  ✓ Response time (p95): < 200ms"
echo "  ✓ Error rate: < 1%"
echo "  ✓ Throughput: > 100 req/s"
echo ""
echo "Review the generated reports for detailed metrics."
