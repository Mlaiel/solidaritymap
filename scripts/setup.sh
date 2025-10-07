#!/bin/bash
# Setup script for IA2GOOD infrastructure

set -e  # Exit on error

echo "🚀 Setting up IA2GOOD infrastructure..."

# Colors for output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check if .env exists, if not create from example
if [ ! -f .env ]; then
    echo -e "${YELLOW}Creating .env file from .env.example...${NC}"
    cp .env.example .env
    echo -e "${GREEN}✓ .env file created. Please update with your actual values.${NC}"
else
    echo -e "${GREEN}✓ .env file already exists${NC}"
fi

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.11 or higher."
    exit 1
fi

echo -e "${GREEN}✓ Python $(python3 --version) detected${NC}"

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating Python virtual environment..."
    python3 -m venv venv
    echo -e "${GREEN}✓ Virtual environment created${NC}"
fi

# Activate virtual environment
source venv/bin/activate

# Install Python dependencies
echo "Installing Python dependencies..."
pip install --upgrade pip
pip install -r requirements.txt
echo -e "${GREEN}✓ Python dependencies installed${NC}"

# Check if Node.js is installed
if ! command -v node &> /dev/null; then
    echo "❌ Node.js is not installed. Please install Node.js 20 or higher."
    exit 1
fi

echo -e "${GREEN}✓ Node.js $(node --version) detected${NC}"

# Install Node.js dependencies
echo "Installing Node.js dependencies..."
npm install
echo -e "${GREEN}✓ Node.js dependencies installed${NC}"

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo -e "${YELLOW}⚠ Docker is not installed. Please install Docker to run services.${NC}"
else
    echo -e "${GREEN}✓ Docker $(docker --version) detected${NC}"
    
    # Check if docker-compose is available
    if command -v docker-compose &> /dev/null || docker compose version &> /dev/null; then
        echo -e "${GREEN}✓ Docker Compose detected${NC}"
    else
        echo -e "${YELLOW}⚠ Docker Compose is not installed${NC}"
    fi
fi

# Initialize Alembic if not already initialized
if [ ! -f "alembic.ini" ]; then
    echo "Initializing Alembic..."
    alembic init database/migrations/alembic
    echo -e "${GREEN}✓ Alembic initialized${NC}"
fi

echo ""
echo -e "${GREEN}✅ Setup complete!${NC}"
echo ""
echo "Next steps:"
echo "1. Update .env file with your actual configuration values"
echo "2. Start services: cd infrastructure/docker && docker-compose up -d"
echo "3. Run database migrations: alembic upgrade head"
echo "4. Start backend: uvicorn microservices.main:app --reload"
echo "5. Start frontend: npm run dev"
echo ""
echo "For more information, see docs/guides/setup.md"
