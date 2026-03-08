from __future__ import annotations
import argparse
from datetime import datetime, timezone
from pathlib import Path
import pandas as pd
from common.io import ensure_dir
from glue_jobs.utils import expected_columns_for_dataset, safe_div, thresholds, utc_ts
def freshness_delay_minutes(series: pd.Series) -> float:
    parsed = pd.to_datetime(series, errors="coerce", utc=True); latest = parsed.max()
    if pd.isna(latest): return 999999.0
    now = pd.Timestamp(datetime.now(timezone.utc))
    return float((now - latest).total_seconds() / 60.0)
def invalid_value_pct(dataset_name: str, df: pd.DataFrame) -> float:
    if dataset_name == "orders":
        if "amount" not in df.columns: return 1.0
        invalid = (pd.to_numeric(df["amount"], errors="coerce").fillna(-1) <= 0).sum()
        return float(safe_div(invalid, len(df)))
    if dataset_name == "inventory":
        if "stock_level" not in df.columns: return 1.0
        invalid = (pd.to_numeric(df["stock_level"], errors="coerce").fillna(-1) < 0).sum()
        return float(safe_div(invalid, len(df)))
    return 0.0
def ts_col(dataset_name: str) -> str | None:
    return {"orders":"order_time","payments":"payment_time","inventory":"updated_at","users":"signup_date"}.get(dataset_name)
def build_metrics_for_dataset(run_id: str, dataset_name: str, df: pd.DataFrame) -> list[dict]:
    th = thresholds(); recorded_at = utc_ts(); metrics=[]
    expected = expected_columns_for_dataset(dataset_name)
    schema_match = int(all(c in df.columns for c in expected))
    metrics.append({"run_id":run_id,"dataset_name":dataset_name,"metric_name":"schema_match","metric_value":schema_match,"expected_threshold":"1","status":"PASS" if schema_match==1 else "FAIL","recorded_at":recorded_at})
    row_count = len(df)
    metrics.append({"run_id":run_id,"dataset_name":dataset_name,"metric_name":"row_count","metric_value":row_count,"expected_threshold":">0","status":"PASS" if row_count>0 else "FAIL","recorded_at":recorded_at})
    duplicate_pct = float(safe_div(df.duplicated().sum(), len(df)))
    metrics.append({"run_id":run_id,"dataset_name":dataset_name,"metric_name":"duplicate_pct","metric_value":duplicate_pct,"expected_threshold":str(th["duplicate_pct_threshold"]),"status":"PASS" if duplicate_pct<=th["duplicate_pct_threshold"] else "FAIL","recorded_at":recorded_at})
    for col in [c for c in expected if c in df.columns][:3]:
        null_pct = float(safe_div(df[col].isna().sum(), len(df)))
        metrics.append({"run_id":run_id,"dataset_name":dataset_name,"metric_name":f"null_pct::{col}","metric_value":null_pct,"expected_threshold":str(th["null_pct_threshold"]),"status":"PASS" if null_pct<=th["null_pct_threshold"] else "FAIL","recorded_at":recorded_at})
    tcol = ts_col(dataset_name)
    freshness = freshness_delay_minutes(df[tcol]) if tcol and tcol in df.columns else 999999.0
    metrics.append({"run_id":run_id,"dataset_name":dataset_name,"metric_name":"freshness_delay_minutes","metric_value":freshness,"expected_threshold":str(th["freshness_delay_minutes"]),"status":"PASS" if freshness<=th["freshness_delay_minutes"] else "FAIL","recorded_at":recorded_at})
    invalid_pct = invalid_value_pct(dataset_name, df)
    metrics.append({"run_id":run_id,"dataset_name":dataset_name,"metric_name":"invalid_value_pct","metric_value":invalid_pct,"expected_threshold":str(th["invalid_value_pct_threshold"]),"status":"PASS" if invalid_pct<=th["invalid_value_pct_threshold"] else "FAIL","recorded_at":recorded_at})
    return metrics
def main() -> None:
    p=argparse.ArgumentParser()
    p.add_argument("--silver-dir", required=True)
    p.add_argument("--metrics-dir", required=True)
    p.add_argument("--run-id", required=True)
    args=p.parse_args()
    silver=Path(args.silver_dir); metrics_dir=Path(args.metrics_dir); ensure_dir(metrics_dir)
    all_metrics=[]
    for ds_dir in silver.iterdir():
        if ds_dir.is_dir():
            df=pd.read_parquet(ds_dir/"data.parquet")
            all_metrics.extend(build_metrics_for_dataset(args.run_id, ds_dir.name, df))
    mdf=pd.DataFrame(all_metrics)
    mdf.to_csv(metrics_dir/"data_quality_metrics.csv", index=False)
    mdf.to_parquet(metrics_dir/"data_quality_metrics.parquet", index=False)
    print(f"Wrote quality metrics to {metrics_dir}")
if __name__ == "__main__":
    main()
