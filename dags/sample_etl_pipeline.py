"""
Sample DAG: Daily Data Processing Pipeline

This is an example automation DAG that demonstrates:
- Task scheduling with cron expressions
- Task dependencies
- Python operators for data processing
"""

from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.bash import BashOperator


def extract_data(**context):
    """Extract data from source"""
    print("Extracting data...")
    data = {"records": 100, "timestamp": str(datetime.now())}
    return data


def transform_data(**context):
    """Transform extracted data"""
    print("Transforming data...")
    ti = context['ti']
    data = ti.xcom_pull(task_ids='extract')
    print(f"Processing {data['records']} records from {data['timestamp']}")
    transformed = {"processed_records": data['records'] * 2}
    return transformed


def load_data(**context):
    """Load transformed data to destination"""
    print("Loading data...")
    ti = context['ti']
    data = ti.xcom_pull(task_ids='transform')
    print(f"Loaded {data['processed_records']} processed records")
    return "Success"


# Default arguments for the DAG
default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

# Define the DAG
with DAG(
    'sample_etl_pipeline',
    default_args=default_args,
    description='A simple ETL pipeline automation',
    schedule_interval='@daily',  # Run once a day
    start_date=datetime(2024, 1, 1),
    catchup=False,
    tags=['example', 'etl'],
) as dag:

    # Task 1: Start
    start = BashOperator(
        task_id='start',
        bash_command='echo "Starting ETL Pipeline..."',
    )

    # Task 2: Extract data
    extract = PythonOperator(
        task_id='extract',
        python_callable=extract_data,
        provide_context=True,
    )

    # Task 3: Transform data
    transform = PythonOperator(
        task_id='transform',
        python_callable=transform_data,
        provide_context=True,
    )

    # Task 4: Load data
    load = PythonOperator(
        task_id='load',
        python_callable=load_data,
        provide_context=True,
    )

    # Task 5: End
    end = BashOperator(
        task_id='end',
        bash_command='echo "ETL Pipeline completed successfully!"',
    )

    # Define task dependencies
    start >> extract >> transform >> load >> end
