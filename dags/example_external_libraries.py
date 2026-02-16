"""
Example: Working with External Libraries

This DAG demonstrates how to use external Python libraries
in your Airflow tasks. Make sure to add any required packages
to requirements.txt before using them.
"""

from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator


def example_with_json(**context):
    """Example using built-in json module"""
    import json
    
    data = {
        "name": "Airflow Example",
        "version": "1.0",
        "features": ["scheduling", "monitoring", "orchestration"]
    }
    
    json_str = json.dumps(data, indent=2)
    print(f"JSON data:\n{json_str}")
    
    return data


def example_with_datetime(**context):
    """Example working with dates and times"""
    from datetime import datetime, timedelta
    
    now = datetime.now()
    yesterday = now - timedelta(days=1)
    next_week = now + timedelta(weeks=1)
    
    print(f"Current time: {now}")
    print(f"Yesterday: {yesterday}")
    print(f"Next week: {next_week}")
    
    return {
        "current": str(now),
        "yesterday": str(yesterday),
        "next_week": str(next_week)
    }


def example_with_requests(**context):
    """
    Example making HTTP requests
    Note: Uncomment the code below if you want to make actual requests
    """
    # import requests
    
    # Simulated HTTP request
    print("Making HTTP request to external API...")
    
    # Uncomment to make real request:
    # response = requests.get('https://api.example.com/data')
    # data = response.json()
    # print(f"Response: {data}")
    
    # Simulated response
    simulated_response = {
        "status": "success",
        "message": "This is a simulated response"
    }
    
    print(f"Response: {simulated_response}")
    return simulated_response


# Default arguments
default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'email_on_failure': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

# Define the DAG
with DAG(
    'example_external_libraries',
    default_args=default_args,
    description='Examples of using external libraries in Airflow',
    schedule_interval=None,  # Manual trigger only
    start_date=datetime(2024, 1, 1),
    catchup=False,
    tags=['example', 'tutorial'],
) as dag:

    # Task 1: JSON example
    json_task = PythonOperator(
        task_id='json_example',
        python_callable=example_with_json,
    )

    # Task 2: DateTime example
    datetime_task = PythonOperator(
        task_id='datetime_example',
        python_callable=example_with_datetime,
    )

    # Task 3: Requests example
    requests_task = PythonOperator(
        task_id='requests_example',
        python_callable=example_with_requests,
    )

    # Define dependencies - all tasks can run in parallel
    [json_task, datetime_task, requests_task]
