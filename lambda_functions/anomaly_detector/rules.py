from __future__ import annotations
import pandas as pd
from common.config import load_json_config
from common.utils import new_id
THRESHOLDS = load_json_config("thresholds.json")
def severity_for_change(ratio: float) -> str:
    if ratio >= 0.8: return "CRITICAL"
    if ratio >= 0.5: return "HIGH"
    if ratio >= 0.25: return "MEDIUM"
    return "LOW"
def detect_from_metrics(current_metrics: pd.DataFrame, historical_metrics: pd.DataFrame | None = None) -> list[dict]:
    anomalies=[]
    def latest(dataset: str, metric: str):
        rows=current_metrics[(current_metrics["dataset_name"]==dataset)&(current_metrics["metric_name"]==metric)]
        return None if rows.empty else rows.iloc[0]
    for dataset in current_metrics["dataset_name"].dropna().unique().tolist():
        row=latest(dataset,"row_count")
        if row is not None:
            actual=float(row["metric_value"]); expected=None
            if historical_metrics is not None and not historical_metrics.empty:
                hist=historical_metrics[(historical_metrics["dataset_name"]==dataset)&(historical_metrics["metric_name"]=="row_count")]
                if not hist.empty: expected=float(hist["metric_value"].mean())
            if expected and expected > 0:
                drop=max((expected-actual)/expected,0); spike=max((actual-expected)/expected,0)
                if drop >= THRESHOLDS["row_count_drop_pct"]:
                    anomalies.append({"anomaly_id":new_id("an"),"dataset_name":dataset,"anomaly_type":"row_count_drop","actual_value":actual,"expected_value":expected,"severity":severity_for_change(drop),"details":{"drop_ratio":drop}})
                elif spike >= THRESHOLDS["row_count_spike_pct"]:
                    anomalies.append({"anomaly_id":new_id("an"),"dataset_name":dataset,"anomaly_type":"row_count_spike","actual_value":actual,"expected_value":expected,"severity":severity_for_change(spike),"details":{"spike_ratio":spike}})
        dup=latest(dataset,"duplicate_pct")
        if dup is not None and float(dup["metric_value"]) > THRESHOLDS["duplicate_pct_threshold"]:
            anomalies.append({"anomaly_id":new_id("an"),"dataset_name":dataset,"anomaly_type":"duplicate_spike","actual_value":float(dup["metric_value"]),"expected_value":THRESHOLDS["duplicate_pct_threshold"],"severity":"HIGH","details":{}})
        fresh=latest(dataset,"freshness_delay_minutes")
        if fresh is not None and float(fresh["metric_value"]) > THRESHOLDS["freshness_delay_minutes"]:
            anomalies.append({"anomaly_id":new_id("an"),"dataset_name":dataset,"anomaly_type":"freshness_delay","actual_value":float(fresh["metric_value"]),"expected_value":THRESHOLDS["freshness_delay_minutes"],"severity":"HIGH","details":{}})
        null_rows=current_metrics[(current_metrics["dataset_name"]==dataset)&(current_metrics["metric_name"].astype(str).str.startswith("null_pct::"))]
        for _, nr in null_rows.iterrows():
            if float(nr["metric_value"]) > THRESHOLDS["null_pct_threshold"]:
                anomalies.append({"anomaly_id":new_id("an"),"dataset_name":dataset,"anomaly_type":"null_spike","actual_value":float(nr["metric_value"]),"expected_value":THRESHOLDS["null_pct_threshold"],"severity":"MEDIUM","details":{"column":str(nr["metric_name"]).split("::",1)[1]}})
        schema=latest(dataset,"schema_match")
        if schema is not None and int(schema["metric_value"]) == 0:
            anomalies.append({"anomaly_id":new_id("an"),"dataset_name":dataset,"anomaly_type":"schema_drift","actual_value":0,"expected_value":1,"severity":"CRITICAL","details":{}})
    return anomalies
