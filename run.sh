#!/bin/bash
# Development server startup script

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${YELLOW}OT Simulation Platform - Development Server${NC}"

# Check if .env file exists, create from example if not
if [ ! -f ".env" ]; then
    echo -e "${YELLOW}Creating .env file from .env.example${NC}"
    cp .env.example .env
fi

# Check if Poetry is installed
if ! command -v poetry &> /dev/null; then
    echo -e "${RED}Poetry is not installed. Please install it first:${NC}"
    echo "https://python-poetry.org/docs/#installation"
    exit 1
fi

# Install dependencies
echo -e "${YELLOW}Installing dependencies...${NC}"
poetry install

# Run the server
echo -e "${GREEN}Starting the development server...${NC}"
poetry run uvicorn backend.app.main:app --reload --host 0.0.0.0 --port 8000
