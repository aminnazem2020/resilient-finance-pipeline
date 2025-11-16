from airflow import DAG
from airflow.operators.python_operator import PythonOperator
from datetime import datetime
from etl.extract import extract
from etl.transform import transform
from etl.load import load
from monitoring.monitor import check_anomalies

with DAG(
    'month_end_finance_pipeline',
    start_date=datetime(2025, 1, 1),
    schedule_interval='@monthly',
    catchup=False
) as dag:

    task_extract = PythonOperator(task_id='extract', python_callable=extract)
    task_transform = PythonOperator(task_id='transform', python_callable=transform)
    task_load = PythonOperator(task_id='load', python_callable=load)
    task_monitor = PythonOperator(task_id='monitor', python_callable=check_anomalies)

    task_extract >> task_transform >> task_load >> task_monitor
