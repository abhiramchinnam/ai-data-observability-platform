from __future__ import annotations
def build_incident_prompt(anomaly: dict) -> str:
    return f"""You are assisting a data engineering operations team.

Dataset: {anomaly.get('dataset_name')}
Anomaly Type: {anomaly.get('anomaly_type')}
Actual Value: {anomaly.get('actual_value')}
Expected Value: {anomaly.get('expected_value')}
Severity: {anomaly.get('severity')}
Additional Details: {anomaly.get('details', {})}

Task:
1. Explain the likely technical cause.
2. Explain the likely business impact.
3. Recommend the next action for a data engineering team.
4. Keep the response concise and practical.

Return JSON with keys:
summary, likely_cause, business_impact, recommendation, severity
""".strip()
