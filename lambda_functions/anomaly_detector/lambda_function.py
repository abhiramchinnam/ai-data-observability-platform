from __future__ import annotations
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
import pandas as pd
from lambda_functions.anomaly_detector.rules import detect_from_metrics
def lambda_handler(event: dict[str, Any], context: Any) -> dict[str, Any]:
    current_path=Path(event["current_metrics_path"])
    historical_path=Path(event["historical_metrics_path"]) if event.get("historical_metrics_path") else None
    output_path=Path(event["output_path"]); run_id=event["run_id"]
    current_df=pd.read_csv(current_path)
    historical_df=pd.read_csv(historical_path) if historical_path and historical_path.exists() else pd.DataFrame()
    anomalies=detect_from_metrics(current_df, historical_df)
    now=datetime.now(timezone.utc).isoformat()
    rows=[]
    for a in anomalies:
        a["run_id"]=run_id; a["detected_at"]=now; rows.append(a)
    out_df=pd.DataFrame(rows); output_path.parent.mkdir(parents=True, exist_ok=True); out_df.to_csv(output_path, index=False)
    return {"statusCode":200, "body":json.dumps({"count":len(rows)})}
