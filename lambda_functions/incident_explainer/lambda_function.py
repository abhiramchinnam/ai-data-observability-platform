from __future__ import annotations
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
import pandas as pd
from lambda_functions.incident_explainer.llm_client import explain_incident
from lambda_functions.incident_explainer.prompt_builder import build_incident_prompt
def lambda_handler(event: dict[str, Any], context: Any) -> dict[str, Any]:
    anomalies_path=Path(event["anomalies_path"]); output_path=Path(event["output_path"])
    anomalies_df=pd.read_csv(anomalies_path); reports=[]
    for _, row in anomalies_df.iterrows():
        anomaly=row.to_dict(); result=explain_incident(build_incident_prompt(anomaly))
        reports.append({"anomaly_id":anomaly["anomaly_id"],"summary":result.get("summary",""),"likely_cause":result.get("likely_cause",""),"business_impact":result.get("business_impact",""),"recommendation":result.get("recommendation",""),"severity":result.get("severity", anomaly.get("severity","MEDIUM")),"generated_at":datetime.now(timezone.utc).isoformat()})
    pdf=pd.DataFrame(reports); output_path.parent.mkdir(parents=True, exist_ok=True); pdf.to_csv(output_path, index=False)
    return {"statusCode":200, "body":json.dumps({"count":len(pdf)})}
