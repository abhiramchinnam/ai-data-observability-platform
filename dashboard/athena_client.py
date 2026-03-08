from __future__ import annotations
from pathlib import Path
import pandas as pd
def load_local_metrics(local_dir: str):
    p=Path(local_dir)
    metrics = pd.read_csv(p/"data_quality_metrics.csv") if (p/"data_quality_metrics.csv").exists() else pd.DataFrame()
    anomalies = pd.read_csv(p/"anomaly_events.csv") if (p/"anomaly_events.csv").exists() else pd.DataFrame()
    reports = pd.read_csv(p/"incident_reports.csv") if (p/"incident_reports.csv").exists() else pd.DataFrame()
    return metrics, anomalies, reports
