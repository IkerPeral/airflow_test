"""
Sample DAG: API Data Collection

This DAG demonstrates:
- HTTP requests to external APIs
- Data validation and error handling
- Dynamic task generation
- Email notifications (when configured)
"""

from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.bash import BashOperator
import json


def fetch_api_data(**context):
    """
    Simulate fetching data from an external API
    In production, use requests library or HTTPOperator
    """
    print("Fetching data from API...")
    
    # Simulated API response
    api_data = {
        "status": "success",
        "data": [
            {"id": 1, "name": "Item 1", "value": 100},
            {"id": 2, "name": "Item 2", "value": 200},
            {"id": 3, "name": "Item 3", "value": 300},
        ],
        "timestamp": str(datetime.now())
    }
    
    print(f"Fetched {len(api_data['data'])} items")
    return api_data


def validate_data(**context):
    """Validate the fetched data"""
    ti = context['ti']
    data = ti.xcom_pull(task_ids='fetch_api')
    
    print("Validating data...")
    
    if data['status'] != 'success':
        raise ValueError("API returned error status")
    
    if not data['data']:
        raise ValueError("No data received from API")
    
    # Validate each item
    for item in data['data']:
        if 'id' not in item or 'name' not in item or 'value' not in item:
            raise ValueError(f"Invalid item format: {item}")
    
    print(f"Validation passed: {len(data['data'])} items are valid")
    return True


def process_data(**context):
    """Process the validated data"""
    ti = context['ti']
    data = ti.xcom_pull(task_ids='fetch_api')
    
    print("Processing data...")
    
    # Calculate statistics
    values = [item['value'] for item in data['data']]
    stats = {
        "total": sum(values),
        "average": sum(values) / len(values),
        "count": len(values),
        "min": min(values),
        "max": max(values)
    }
    
    print(f"Processing complete: {json.dumps(stats, indent=2)}")
    return stats


def save_results(**context):
    """Save processed results"""
    ti = context['ti']
    stats = ti.xcom_pull(task_ids='process_data')
    
    print("Saving results...")
    print(f"Results: {json.dumps(stats, indent=2)}")
    
    # In production, save to database, file, or cloud storage
    return "Results saved successfully"


# Default arguments
default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 2,
    'retry_delay': timedelta(minutes=5),
}

# Define the DAG
with DAG(
    'api_data_collection',
    default_args=default_args,
    description='Automated API data collection and processing',
    schedule_interval='0 */6 * * *',  # Run every 6 hours
    start_date=datetime(2024, 1, 1),
    catchup=False,
    tags=['api', 'data-collection'],
) as dag:

    # Task 1: Start task
    start = BashOperator(
        task_id='start',
        bash_command='echo "Starting API data collection at $(date)"',
    )

    # Task 2: Fetch data from API
    fetch_api = PythonOperator(
        task_id='fetch_api',
        python_callable=fetch_api_data,
        provide_context=True,
    )

    # Task 3: Validate data
    validate = PythonOperator(
        task_id='validate_data',
        python_callable=validate_data,
        provide_context=True,
    )

    # Task 4: Process data
    process = PythonOperator(
        task_id='process_data',
        python_callable=process_data,
        provide_context=True,
    )

    # Task 5: Save results
    save = PythonOperator(
        task_id='save_results',
        python_callable=save_results,
        provide_context=True,
    )

    # Task 6: End task
    end = BashOperator(
        task_id='end',
        bash_command='echo "API data collection completed at $(date)"',
    )

    # Define task dependencies
    start >> fetch_api >> validate >> process >> save >> end
