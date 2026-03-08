from __future__ import annotations
import json
from typing import Any
import pandas as pd
import requests
from common.aws import sns_client
from common.config import env
def lambda_handler(event: dict[str, Any], context: Any) -> dict[str, Any]:
    reports_path=event["reports_path"]; topic_arn=env("SNS_TOPIC_ARN"); slack=env("SLACK_WEBHOOK_URL")
    df=pd.read_csv(reports_path); sent=0
    for _, row in df.iterrows():
        if str(row.get("severity","")).upper() in {"HIGH","CRITICAL"}:
            msg=f"[{row['severity']}] anomaly_id={row['anomaly_id']} | {row['summary']} | action={row['recommendation']}"
            if topic_arn: sns_client().publish(TopicArn=topic_arn, Subject="AI Data Observability Alert", Message=msg)
            if slack: requests.post(slack, json={"text":msg}, timeout=10)
            sent += 1
    return {"statusCode":200, "body":json.dumps({"alerts_sent":sent})}
