from __future__ import annotations
import pandas as pd
import plotly.express as px
def pass_fail_chart(metrics: pd.DataFrame):
    counts=metrics.groupby("status").size().reset_index(name="count")
    return px.bar(counts, x="status", y="count", title="PASS vs FAIL metrics")
def row_count_over_time_chart(metrics: pd.DataFrame):
    subset=metrics[metrics["metric_name"]=="row_count"].copy()
    if subset.empty: return None
    subset["recorded_at"]=pd.to_datetime(subset["recorded_at"], errors="coerce")
    subset["metric_value"]=pd.to_numeric(subset["metric_value"], errors="coerce")
    return px.line(subset, x="recorded_at", y="metric_value", color="dataset_name", title="Row count over time")
def anomaly_severity_chart(anomalies: pd.DataFrame):
    if anomalies.empty: return None
    counts=anomalies.groupby("severity").size().reset_index(name="count")
    return px.bar(counts, x="severity", y="count", title="Anomalies by severity")
