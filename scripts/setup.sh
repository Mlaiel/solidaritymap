#!/bin/bash

# IA2GOOD Infrastructure Setup Script
# This script initializes the development environment

set -e

echo "🚀 IA2GOOD Infrastructure Setup"
echo "================================"

# Colors for output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Check if .env exists
if [ ! -f .env ]; then
    echo -e "${YELLOW}⚠️  .env file not found, creating from .env.example${NC}"
    cp .env.example .env
    echo -e "${GREEN}✅ .env file created. Please update it with your configuration.${NC}"
    exit 0
fi

echo -e "${GREEN}✅ .env file found${NC}"

# Check Python version
echo ""
echo "Checking Python version..."
PYTHON_VERSION=$(python --version 2>&1 | awk '{print $2}')
echo "Python version: $PYTHON_VERSION"

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo -e "${YELLOW}Creating Python virtual environment...${NC}"
    python -m venv venv
    echo -e "${GREEN}✅ Virtual environment created${NC}"
fi

# Activate virtual environment
echo ""
echo "Activating virtual environment..."
source venv/bin/activate

# Install Python dependencies
echo ""
echo "Installing Python dependencies..."
pip install -r requirements.txt

echo -e "${GREEN}✅ Python dependencies installed${NC}"

# Check if Docker is running
echo ""
echo "Checking Docker..."
if ! docker info > /dev/null 2>&1; then
    echo -e "${RED}❌ Docker is not running. Please start Docker and try again.${NC}"
    exit 1
fi
echo -e "${GREEN}✅ Docker is running${NC}"

# Check if PostgreSQL is running
echo ""
echo "Checking PostgreSQL..."
if docker ps | grep -q postgres; then
    echo -e "${GREEN}✅ PostgreSQL is already running${NC}"
else
    echo -e "${YELLOW}Starting PostgreSQL with Docker Compose...${NC}"
    docker-compose up -d postgres
    echo "Waiting for PostgreSQL to be ready..."
    sleep 5
    echo -e "${GREEN}✅ PostgreSQL started${NC}"
fi

# Check if Redis is running
echo ""
echo "Checking Redis..."
if docker ps | grep -q redis; then
    echo -e "${GREEN}✅ Redis is already running${NC}"
else
    echo -e "${YELLOW}Starting Redis with Docker Compose...${NC}"
    docker-compose up -d redis
    echo "Waiting for Redis to be ready..."
    sleep 3
    echo -e "${GREEN}✅ Redis started${NC}"
fi

# Run database migrations
echo ""
echo "Running database migrations..."
cd microservices/ia2good
alembic upgrade head || echo -e "${YELLOW}⚠️  No migrations found or already applied${NC}"
cd ../..

echo ""
echo -e "${GREEN}✅ Setup complete!${NC}"
echo ""
echo "Next steps:"
echo "1. Update .env file with your API keys and configuration"
echo "2. Start the backend: uvicorn main:app --reload"
echo "3. Start the frontend: npm run dev"
echo "4. Visit http://localhost:8000/docs for API documentation"
echo ""
echo "For more information, see docs/guides/setup.md"
