# Contributing to Apache Airflow Automation

Thank you for your interest in contributing to this project! This guide will help you get started.

## Development Setup

1. **Fork and Clone**
   ```bash
   git clone https://github.com/yourusername/airflow_test.git
   cd airflow_test
   ```

2. **Set up Development Environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Test Your Setup**
   ```bash
   make test
   ```

## Creating New DAGs

When creating a new DAG, follow these guidelines:

### File Structure
- Place all DAG files in the `dags/` directory
- Use descriptive names: `my_workflow_name.py`
- Include docstrings explaining the DAG's purpose

### Code Style
```python
"""
Brief description of what this DAG does

Detailed explanation of:
- Data sources
- Processing steps
- Expected outputs
"""

from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator

def my_task(**context):
    """Task docstring explaining what it does"""
    # Task implementation
    pass

default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'email_on_failure': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

with DAG(
    'my_dag_id',
    default_args=default_args,
    description='Clear description',
    schedule_interval='@daily',
    start_date=datetime(2024, 1, 1),
    catchup=False,
    tags=['category', 'subcategory'],
) as dag:
    
    task = PythonOperator(
        task_id='my_task',
        python_callable=my_task,
    )
```

### Best Practices

1. **Idempotency**: Tasks should produce the same result when run multiple times
2. **Atomicity**: Each task should be a single, focused operation
3. **Dependencies**: Use `>>` operator to define clear task dependencies
4. **Error Handling**: Use try-except blocks and provide meaningful error messages
5. **Testing**: Test your DAG syntax with `python3 -m py_compile dags/your_dag.py`
6. **Documentation**: Include docstrings for all functions and DAGs

### Scheduling

Choose appropriate schedule intervals:
- `@once`: One-time execution
- `@hourly`: Every hour
- `@daily`: Once per day at midnight
- `@weekly`: Once per week
- `@monthly`: Once per month
- Cron expressions: `0 */6 * * *` (every 6 hours)

## Testing

### Syntax Testing
```bash
make test
```

### DAG Validation
```bash
# Test a specific DAG
python3 -m py_compile dags/your_dag.py

# Import check
python3 -c "from dags.your_dag import dag"
```

### Running Tests Locally
```bash
# Start Airflow
make start

# Access UI at http://localhost:8080
# Trigger your DAG manually and verify it works

# Stop Airflow
make stop
```

## Pull Request Process

1. **Create a Branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make Your Changes**
   - Write clean, documented code
   - Test your changes thoroughly
   - Ensure no syntax errors

3. **Commit Your Changes**
   ```bash
   git add .
   git commit -m "Description of changes"
   ```

4. **Push and Create PR**
   ```bash
   git push origin feature/your-feature-name
   ```
   Then create a Pull Request on GitHub

5. **PR Checklist**
   - [ ] Code follows the style guidelines
   - [ ] DAGs have proper documentation
   - [ ] Syntax has been validated
   - [ ] Changes have been tested locally
   - [ ] Commit messages are clear and descriptive

## Common Issues and Solutions

### Issue: DAG not appearing in UI
**Solution**: Check for Python syntax errors and import issues
```bash
python3 -m py_compile dags/your_dag.py
```

### Issue: Task failing with import error
**Solution**: Ensure all dependencies are in requirements.txt
```bash
pip install your-missing-package
# Then add to requirements.txt
```

### Issue: Scheduler not picking up changes
**Solution**: Restart the scheduler
```bash
make restart
```

## Code Review Guidelines

When reviewing code, check for:
- Proper error handling
- Clear documentation
- Efficient task design
- Security considerations (no hardcoded credentials)
- Proper use of XCom for inter-task communication

## Questions?

If you have questions or need help:
1. Check the [Apache Airflow Documentation](https://airflow.apache.org/docs/)
2. Review existing DAGs in the `dags/` directory
3. Open an issue for discussion

Thank you for contributing!
