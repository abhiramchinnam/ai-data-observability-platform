from __future__ import annotations
import os
import shutil
import subprocess
import sys
from pathlib import Path

from common.io import ensure_dir
from common.utils import utc_now_iso

BASE = Path(__file__).resolve().parent
TMP = BASE / "tmp_demo"
LOCAL = BASE / "dashboard" / "local_data"

# So subprocess scripts (data_generator, glue_jobs, etc.) can import common
_env = {**os.environ, "PYTHONPATH": str(BASE)}


def run(cmd: list[str]) -> None:
    if cmd and cmd[0] == "python":
        cmd = [sys.executable, *cmd[1:]]
    print("Running:", " ".join(cmd))
    subprocess.run(cmd, check=True, cwd=BASE, env=_env)
def main() -> None:
    if TMP.exists(): shutil.rmtree(TMP)
    TMP.mkdir()
    run_id=utc_now_iso()
    sample=TMP/"sample_data"; bronze=TMP/"bronze"; silver=TMP/"silver"; gold=TMP/"gold"; quarantine=TMP/"quarantine"; metrics=TMP/"metrics"; anomalies=TMP/"anomalies"; incidents=TMP/"incidents"; hist=TMP/"historical"
    run(["python","data_generator/run_generation.py","--output-dir",str(sample),"--anomaly","row_drop"])
    run(["python","glue_jobs/bronze_ingestion_job.py","--input-dir",str(sample),"--output-dir",str(bronze),"--run-id",run_id])
    run(["python","glue_jobs/silver_transform_job.py","--input-dir",str(bronze),"--output-dir",str(silver),"--quarantine-dir",str(quarantine)])
    run(["python","glue_jobs/gold_aggregation_job.py","--silver-dir",str(silver),"--gold-dir",str(gold)])
    run(["python","glue_jobs/data_quality_job.py","--silver-dir",str(silver),"--metrics-dir",str(metrics),"--run-id",run_id])
    ensure_dir(hist)
    ensure_dir(anomalies)
    ensure_dir(incidents)
    shutil.copy(metrics/"data_quality_metrics.csv", hist/"historical_metrics.csv")
    import pandas as pd
    hdf=pd.read_csv(hist/"historical_metrics.csv")
    hdf.loc[(hdf["dataset_name"]=="orders")&(hdf["metric_name"]=="row_count"),"metric_value"]=1000
    hdf.to_csv(hist/"historical_metrics.csv", index=False)
    from lambda_functions.anomaly_detector.lambda_function import lambda_handler as anomaly_handler
    anomaly_handler({"current_metrics_path":str(metrics/"data_quality_metrics.csv"),"historical_metrics_path":str(hist/"historical_metrics.csv"),"output_path":str(anomalies/"anomaly_events.csv"),"run_id":run_id}, None)
    an_df=pd.read_csv(anomalies/"anomaly_events.csv")
    if not an_df.empty:
        reports=[]
        for _, row in an_df.iterrows():
            reports.append({"anomaly_id":row["anomaly_id"],"summary":f"{row['anomaly_type']} detected on {row['dataset_name']}","likely_cause":"Synthetic anomaly injected for demo run.","business_impact":"Potential downstream reporting and dashboard accuracy issue.","recommendation":"Inspect upstream data source and rerun affected Glue job.","severity":row["severity"],"generated_at":run_id})
        pd.DataFrame(reports).to_csv(incidents/"incident_reports.csv", index=False)
    else:
        pd.DataFrame(columns=["anomaly_id","summary","likely_cause","business_impact","recommendation","severity","generated_at"]).to_csv(incidents/"incident_reports.csv", index=False)
    ensure_dir(LOCAL)
    shutil.copy(metrics/"data_quality_metrics.csv", LOCAL/"data_quality_metrics.csv")
    shutil.copy(anomalies/"anomaly_events.csv", LOCAL/"anomaly_events.csv")
    shutil.copy(incidents/"incident_reports.csv", LOCAL/"incident_reports.csv")
    print(f"Local dashboard data ready in {LOCAL}")
if __name__ == "__main__":
    main()
