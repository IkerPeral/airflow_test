# Apache Airflow Automation

This repository contains an Apache Airflow setup for workflow automation and orchestration.

⚠️ **Security Notice**: This repository uses Apache Airflow 2.10.4, which has a known vulnerability related to proxy credential exposure in logs. See [SECURITY.md](SECURITY.md) for details and mitigation strategies. This is suitable for testing and learning environments. For production use, review security recommendations.

## Overview

Apache Airflow is an open-source platform for programmatically authoring, scheduling, and monitoring workflows. This setup includes:

- **Sample ETL Pipeline**: A daily data processing automation demonstrating Extract, Transform, Load operations
- **Docker Compose**: Easy deployment with PostgreSQL backend
- **Modular Structure**: Organized folders for DAGs, plugins, logs, and configuration

## Project Structure

```
.
├── dags/                   # Airflow DAG definitions
│   └── sample_etl_pipeline.py
├── plugins/                # Custom Airflow plugins
├── logs/                   # Airflow logs (gitignored)
├── config/                 # Airflow configuration files
├── docker-compose.yml      # Docker deployment configuration
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## Prerequisites

- Docker and Docker Compose (recommended)
- OR Python 3.8+ with pip (for local installation)

## Quick Start with Docker

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd airflow_test
   ```

2. **Start Airflow services**
   ```bash
   docker-compose up -d
   ```

3. **Access the Airflow UI**
   - Open your browser to http://localhost:8080
   - Login with:
     - Username: `airflow`
     - Password: `airflow`

4. **Enable and run the sample DAG**
   - Navigate to the DAGs page
   - Toggle the `sample_etl_pipeline` DAG to enable it
   - Click the play button to trigger a manual run

5. **Stop Airflow services**
   ```bash
   docker-compose down
   ```

## Local Installation (Alternative)

If you prefer running Airflow locally without Docker:

1. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Initialize Airflow database**
   ```bash
   export AIRFLOW_HOME=$(pwd)
   airflow db init
   ```

4. **Create an admin user**
   ```bash
   airflow users create \
       --username admin \
       --firstname Admin \
       --lastname User \
       --role Admin \
       --email admin@example.com \
       --password admin
   ```

5. **Start Airflow webserver and scheduler**
   ```bash
   # Terminal 1
   airflow webserver --port 8080
   
   # Terminal 2
   airflow scheduler
   ```

## Sample ETL Pipeline

The included `sample_etl_pipeline.py` demonstrates a basic automation workflow:

1. **Start**: Logs the pipeline start
2. **Extract**: Simulates data extraction from a source
3. **Transform**: Processes the extracted data
4. **Load**: Loads the transformed data to a destination
5. **End**: Logs completion

**Schedule**: Runs daily (`@daily`)

**Key Features**:
- Task dependencies using the `>>` operator
- XCom for inter-task communication
- Python and Bash operators
- Configurable retries and timeouts

## Creating Your Own DAGs

To create a new automation workflow:

1. Create a new Python file in the `dags/` directory
2. Import required operators and modules
3. Define your tasks and their dependencies
4. Save the file - Airflow will automatically detect it

Example DAG structure:
```python
from datetime import datetime
from airflow import DAG
from airflow.operators.python import PythonOperator

def my_task():
    print("Hello from Airflow!")

with DAG(
    'my_dag_id',
    start_date=datetime(2024, 1, 1),
    schedule_interval='@daily',
    catchup=False,
) as dag:
    
    task = PythonOperator(
        task_id='my_task',
        python_callable=my_task,
    )
```

## Common Schedule Intervals

- `@once`: Run once
- `@hourly`: Run every hour
- `@daily`: Run once a day at midnight
- `@weekly`: Run once a week
- `@monthly`: Run once a month
- `0 0 * * *`: Cron expression (midnight daily)

## Monitoring and Logs

- **Web UI**: View DAG runs, task statuses, and logs at http://localhost:8080
- **Log Files**: Available in the `logs/` directory
- **Task Logs**: Click on any task in the Graph or Tree view to see its logs

## Troubleshooting

**Issue**: DAG not appearing in the UI
- Check for syntax errors in your DAG file
- Ensure the file is in the `dags/` directory
- Check the scheduler logs for import errors

**Issue**: Tasks failing
- Check task logs in the Airflow UI
- Verify dependencies are installed
- Check for permission issues

**Issue**: Database connection errors
- Ensure PostgreSQL container is running: `docker-compose ps`
- Check connection string in docker-compose.yml

## Security

⚠️ **Important Security Information**

This setup uses Apache Airflow 2.10.4, which has a known vulnerability (CVE related to proxy credential exposure in logs). 

**For Testing/Learning**: This version is suitable for development and testing purposes.

**For Production**: Please review [SECURITY.md](SECURITY.md) for:
- Detailed vulnerability information
- Mitigation strategies
- Instructions for upgrading to Airflow 3.x (fully patched)
- Security best practices and hardening guidelines

**Immediate Actions**:
1. **Change default credentials** (username: airflow, password: airflow)
2. Review and implement security recommendations in [SECURITY.md](SECURITY.md)
3. Do not expose this instance to the public internet without proper security measures

## Resources

- [Apache Airflow Documentation](https://airflow.apache.org/docs/)
- [Airflow Best Practices](https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html)
- [DAG Writing Best Practices](https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html#writing-a-dag)
- [Security Considerations](SECURITY.md)

## License

This project is open source and available for educational and commercial use.
