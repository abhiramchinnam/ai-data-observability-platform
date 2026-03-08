from datetime import datetime
from airflow import DAG
from airflow.operators.bash import BashOperator
with DAG(dag_id="ai_data_observability_aws_v2", start_date=datetime(2026,3,1), schedule="@daily", catchup=False, tags=["aws","data-engineering","observability"]) as dag:
    generate_data = BashOperator(task_id="generate_data", bash_command="python data_generator/run_generation.py --output-dir ./sample_data --anomaly none")
    upload_to_s3 = BashOperator(task_id="upload_to_s3", bash_command="python ingestion/upload_to_s3.py --local-dir ./sample_data --bucket {{ var.value.observability_bucket }} --prefix raw --run-id {{ ds_nodash }}")
    bronze_job = BashOperator(task_id="bronze_job", bash_command="echo 'Trigger AWS Glue bronze job here'")
    silver_job = BashOperator(task_id="silver_job", bash_command="echo 'Trigger AWS Glue silver job here'")
    gold_job = BashOperator(task_id="gold_job", bash_command="echo 'Trigger AWS Glue gold job here'")
    quality_job = BashOperator(task_id="quality_job", bash_command="echo 'Trigger AWS Glue quality job here'")
    detect_anomalies = BashOperator(task_id="detect_anomalies", bash_command="echo 'Invoke anomaly Lambda here'")
    explain_incidents = BashOperator(task_id="explain_incidents", bash_command="echo 'Invoke incident explainer Lambda here'")
    generate_data >> upload_to_s3 >> bronze_job >> silver_job >> gold_job >> quality_job >> detect_anomalies >> explain_incidents
