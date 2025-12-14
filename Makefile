# Tech Anxiety Dashboard - Makefile
# Common deployment and development tasks

.PHONY: help build run stop clean logs test install dev-install

# Default target
help:
	@echo "Tech Anxiety Dashboard - Available Commands"
	@echo "==========================================="
	@echo "build        - Build Docker image"
	@echo "run          - Start application with Docker Compose"
	@echo "stop         - Stop application"
	@echo "restart      - Restart application"
	@echo "logs         - View application logs"
	@echo "clean        - Clean up Docker resources"
	@echo "test         - Run test suite"
	@echo "install      - Install dependencies locally"
	@echo "dev-install  - Install development dependencies"
	@echo "dev-run      - Run application locally (development)"

# Docker commands
build:
	docker-compose build

run:
	docker-compose up -d
	@echo "Application started at http://localhost:8501"

stop:
	docker-compose down

restart:
	docker-compose restart

logs:
	docker-compose logs -f

clean:
	docker-compose down -v --rmi all
	docker system prune -f

# Local development commands
install:
	pip install -r requirements-prod.txt

dev-install:
	pip install -r requirements.txt

dev-run:
	streamlit run main.py --server.port 8501

# Testing
test:
	python scripts/run_tests.py --suite all

test-unit:
	python scripts/run_tests.py --suite unit

test-properties:
	python scripts/run_tests.py --suite property

test-integration:
	python scripts/run_tests.py --suite integration

test-ui:
	python scripts/run_tests.py --suite ui

test-performance:
	python scripts/run_tests.py --suite performance

test-coverage:
	python scripts/run_tests.py --suite coverage

test-lint:
	python scripts/run_tests.py --suite lint

test-fast:
	python scripts/run_tests.py --suite fast

test-parallel:
	python scripts/run_tests.py --suite all --parallel

test-ci:
	python scripts/run_tests.py --suite all --quiet

# Legacy pytest commands (for direct pytest usage)
pytest-all:
	pytest tests/ -v --cov=src --cov-report=html --timeout=900

pytest-unit:
	pytest tests/test_schemas.py tests/test_api_fallback.py -v

pytest-properties:
	pytest tests/test_*_properties.py -v --timeout=300

pytest-integration:
	pytest tests/test_integration_e2e.py tests/test_etl_integration.py -v --timeout=600

pytest-ui:
	pytest tests/test_ui_components.py -v --timeout=180

pytest-performance:
	pytest tests/test_performance.py -v --timeout=900 -m performance

# Environment setup
setup-env:
	@if [ ! -f .env ]; then \
		cp .env.template .env; \
		echo "Created .env file from template. Please edit with your API keys."; \
	fi
	@mkdir -p data/cache data/sample logs exports

# Production deployment
deploy-prod: setup-env build run
	@echo "Production deployment complete"

# Development setup
setup-dev: setup-env dev-install
	@echo "Development environment ready"