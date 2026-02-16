#!/bin/bash

# Quick Start Script for Apache Airflow
# This script helps you get started with Airflow quickly

set -e

echo "==================================="
echo "Apache Airflow Quick Start"
echo "==================================="
echo ""

# Check if Docker is installed
if command -v docker &> /dev/null && command -v docker-compose &> /dev/null; then
    echo "✓ Docker and Docker Compose are installed"
    echo ""
    echo "Starting Airflow with Docker..."
    echo ""
    
    # Create .env file if it doesn't exist
    if [ ! -f .env ]; then
        echo "Creating .env file from template..."
        cp .env.example .env
        echo "✓ .env file created"
    fi
    
    # Start services
    echo ""
    echo "Starting Airflow services (this may take a few minutes)..."
    docker-compose up -d
    
    echo ""
    echo "==================================="
    echo "Airflow is starting!"
    echo "==================================="
    echo ""
    echo "Web UI will be available at: http://localhost:8080"
    echo "Login credentials:"
    echo "  Username: airflow"
    echo "  Password: airflow"
    echo ""
    echo "To view logs: docker-compose logs -f"
    echo "To stop Airflow: docker-compose down"
    echo ""
    
else
    echo "Docker is not installed. Using local Python installation..."
    echo ""
    
    # Check if Python is installed
    if ! command -v python3 &> /dev/null; then
        echo "❌ Error: Python 3 is not installed"
        echo "Please install Python 3.8 or later"
        exit 1
    fi
    
    echo "✓ Python 3 is installed"
    echo ""
    
    # Create virtual environment if it doesn't exist
    if [ ! -d "venv" ]; then
        echo "Creating virtual environment..."
        python3 -m venv venv
        echo "✓ Virtual environment created"
    fi
    
    # Activate virtual environment
    echo "Activating virtual environment..."
    source venv/bin/activate
    
    # Install requirements
    echo ""
    echo "Installing Apache Airflow and dependencies..."
    pip install -q --upgrade pip
    pip install -q -r requirements.txt
    
    # Set AIRFLOW_HOME
    export AIRFLOW_HOME=$(pwd)
    
    # Initialize database if needed
    if [ ! -f "airflow.db" ]; then
        echo ""
        echo "Initializing Airflow database..."
        airflow db init
        
        echo ""
        echo "Creating admin user..."
        airflow users create \
            --username admin \
            --firstname Admin \
            --lastname User \
            --role Admin \
            --email admin@example.com \
            --password admin
    fi
    
    echo ""
    echo "==================================="
    echo "Starting Airflow Webserver and Scheduler"
    echo "==================================="
    echo ""
    echo "Web UI will be available at: http://localhost:8080"
    echo "Login credentials:"
    echo "  Username: admin"
    echo "  Password: admin"
    echo ""
    echo "Press Ctrl+C to stop"
    echo ""
    
    # Set up trap to clean up on exit
    trap 'echo ""; echo "Stopping Airflow..."; kill $SCHEDULER_PID 2>/dev/null; exit' EXIT INT TERM
    
    # Start scheduler in background
    airflow scheduler &
    SCHEDULER_PID=$!
    
    # Start webserver
    airflow webserver --port 8080
fi
