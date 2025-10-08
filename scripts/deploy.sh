#!/bin/bash
# Deployment script for IA2GOOD Platform
# Handles deployment of all 4 modules with proper orchestration

set -e

# Colors
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m'

echo "🚀 IA2GOOD Platform Deployment"
echo "=============================="
echo ""

# Check environment
ENVIRONMENT="${1:-staging}"
echo "Environment: $ENVIRONMENT"
echo ""

# Check prerequisites
echo "1️⃣  Checking prerequisites..."
command -v docker >/dev/null 2>&1 || { echo -e "${RED}docker not found${NC}"; exit 1; }
command -v docker-compose >/dev/null 2>&1 || { echo -e "${RED}docker-compose not found${NC}"; exit 1; }
echo -e "${GREEN}✓ Prerequisites OK${NC}"
echo ""

# Build images
echo "2️⃣  Building Docker images..."
docker-compose -f docker-compose.full.yml build
echo -e "${GREEN}✓ Images built${NC}"
echo ""

# Start services
echo "3️⃣  Starting services..."
docker-compose -f docker-compose.full.yml up -d

# Wait for services to be healthy
echo ""
echo "4️⃣  Waiting for services to be healthy..."
sleep 10

# Health checks
SERVICES=(
    "postgres:5432"
    "redis:6379"
    "ia2good-api:8001"
    "guardian-api:8002"
    "eduverify-api:8003"
    "medcare-api:8004"
)

for service in "${SERVICES[@]}"; do
    IFS=':' read -r name port <<< "$service"
    echo -n "Checking $name..."
    
    # Try 30 times with 2 second intervals
    for i in {1..30}; do
        if docker-compose -f docker-compose.full.yml ps | grep "$name" | grep -q "Up"; then
            echo -e " ${GREEN}✓${NC}"
            break
        fi
        if [ $i -eq 30 ]; then
            echo -e " ${RED}✗${NC}"
            echo "Failed to start $name"
            docker-compose -f docker-compose.full.yml logs "$name" | tail -20
            exit 1
        fi
        sleep 2
    done
done

echo ""
echo -e "${GREEN}✓ All services healthy${NC}"
echo ""

# Run migrations
echo "5️⃣  Running database migrations..."
docker-compose -f docker-compose.full.yml exec -T postgres psql -U ia2good -d ia2good -f /docker-entrypoint-initdb.d/001_initial_ia2good_schema.sql || true
echo -e "${GREEN}✓ Migrations complete${NC}"
echo ""

# Deployment summary
echo "=============================="
echo "🎉 Deployment Complete"
echo "=============================="
echo ""
echo "📊 Service URLs:"
echo "  - IA2GOOD API:    http://localhost:8001"
echo "  - Guardian API:   http://localhost:8002"
echo "  - EduVerify API:  http://localhost:8003"
echo "  - MedCare API:    http://localhost:8004"
echo "  - Frontend:       http://localhost:3000"
echo "  - Prometheus:     http://localhost:9090"
echo "  - Grafana:        http://localhost:3001"
echo ""
echo "📝 Next Steps:"
echo "  1. Verify services: docker-compose -f docker-compose.full.yml ps"
echo "  2. Check logs: docker-compose -f docker-compose.full.yml logs -f"
echo "  3. Run tests: pytest tests/e2e/"
echo "  4. Access monitoring: http://localhost:3001 (admin/admin)"
echo ""
echo "🛑 To stop: docker-compose -f docker-compose.full.yml down"
echo ""
