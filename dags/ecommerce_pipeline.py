from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime

with DAG(
    dag_id="ecommerce_pipeline",
    start_date=datetime(2026, 1, 1),
    schedule=None,
    catchup=False
) as dag:

    run_etl = BashOperator(
        task_id="run_etl",
        bash_command="python /opt/airflow/dags/etl.py"
    )