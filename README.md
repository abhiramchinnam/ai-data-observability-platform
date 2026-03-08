# AI Data Observability Platform on AWS (V2)

An AWS-style data engineering portfolio project that monitors e-commerce datasets, computes quality metrics, detects anomalies, and generates AI-powered incident reports.

## Quick Start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python run_local_demo.py
streamlit run dashboard/app.py
```

For AWS usage:
- generate data with `data_generator/run_generation.py`
- upload to S3 using `ingestion/upload_to_s3.py`
- provision infrastructure with Terraform
- upload Glue scripts and Lambda zip files
- trigger the orchestration flow

## Notes

This repository is a production-style scaffold and local demo. Validate IAM permissions, packaging, S3 paths, and Lambda/Glue deployment details in your own AWS account before public demo use.
