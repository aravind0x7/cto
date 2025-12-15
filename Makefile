.PHONY: help install dev lint format type-check test run clean docker-build docker-run

help:
	@echo "OT Simulation Platform - Development Commands"
	@echo ""
	@echo "Available targets:"
	@echo "  make install      - Install project dependencies"
	@echo "  make dev          - Run development server"
	@echo "  make lint         - Run code linting (ruff)"
	@echo "  make format       - Format code with black"
	@echo "  make type-check   - Run type checking (mypy)"
	@echo "  make test         - Run tests"
	@echo "  make check-all    - Run all checks (lint, format, type-check, test)"
	@echo "  make clean        - Clean up generated files"
	@echo "  make docker-build - Build Docker image"
	@echo "  make docker-run   - Run Docker container"

install:
	poetry install

dev:
	poetry run uvicorn backend.app.main:app --reload --host 0.0.0.0 --port 8000

lint:
	poetry run ruff check backend tests

format:
	poetry run black backend tests

format-check:
	poetry run black --check backend tests

type-check:
	poetry run mypy backend

test:
	poetry run pytest

check-all: lint format-check type-check test
	@echo "All checks passed!"

clean:
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete
	find . -type d -name ".pytest_cache" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name ".mypy_cache" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name ".ruff_cache" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name "dist" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name "build" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name "*.egg-info" -exec rm -rf {} + 2>/dev/null || true

docker-build:
	docker build -t ot-sim-platform:latest .

docker-run:
	docker run -p 8000:8000 ot-sim-platform:latest

docker-compose-up:
	docker-compose up

docker-compose-down:
	docker-compose down

.DEFAULT_GOAL := help
