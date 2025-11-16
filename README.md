# Resilient Finance Pipeline Demo

This is a demo project showcasing a **resilient, month-end financial reporting pipeline** using **DevOps + AI principles**.

## Features
- Synthetic month-end data with spikes
- ETL pipeline (Extract, Transform, Load)
- AI-based anomaly detection and monitoring
- Airflow DAG orchestration with retries and alerts
- Unit tests for pipeline reliability

## Installation
```bash
git clone https://github.com/yourusername/resilient-finance-pipeline.git
cd resilient-finance-pipeline
pip install -r requirements.txt
```

## Run
- Generate synthetic data: `python etl/extract.py`
- Run full ETL: `python etl/extract.py && python etl/transform.py && python etl/load.py`
- Start Airflow DAG to automate monthly runs
- Monitor anomalies: `python monitoring/monitor.py`
