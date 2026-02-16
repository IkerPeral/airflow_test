.PHONY: help start stop restart logs clean test install

help:
	@echo "Apache Airflow Automation - Available Commands"
	@echo "=============================================="
	@echo ""
	@echo "  make start       - Start Airflow services"
	@echo "  make stop        - Stop Airflow services"
	@echo "  make restart     - Restart Airflow services"
	@echo "  make logs        - View Airflow logs"
	@echo "  make clean       - Clean up logs and cache files"
	@echo "  make test        - Test DAG syntax"
	@echo "  make install     - Install Python dependencies"
	@echo ""

start:
	@echo "Starting Airflow..."
	@if command -v docker-compose >/dev/null 2>&1; then \
		docker-compose up -d; \
		echo "Airflow started! Visit http://localhost:8080"; \
	else \
		./start-airflow.sh; \
	fi

stop:
	@echo "Stopping Airflow..."
	@if command -v docker-compose >/dev/null 2>&1; then \
		docker-compose down; \
	else \
		pkill -f airflow || true; \
	fi

restart: stop start

logs:
	@if command -v docker-compose >/dev/null 2>&1; then \
		docker-compose logs -f; \
	else \
		if [ -d "logs/scheduler" ] || [ -d "logs/dag_processor_manager" ]; then \
			tail -f logs/scheduler/*.log logs/dag_processor_manager/*.log 2>/dev/null || echo "No log files found. Run Airflow first."; \
		else \
			echo "No log directories found. Run Airflow first."; \
		fi \
	fi

clean:
	@echo "Cleaning up..."
	rm -rf logs/*
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete 2>/dev/null || true
	@echo "Cleanup complete!"

test:
	@echo "Testing DAG syntax..."
	@python3 -m py_compile dags/*.py
	@echo "All DAGs are valid!"

install:
	@echo "Installing dependencies..."
	@if [ -d "venv" ]; then \
		. venv/bin/activate && pip install -r requirements.txt; \
	else \
		pip install -r requirements.txt; \
	fi
	@echo "Installation complete!"
