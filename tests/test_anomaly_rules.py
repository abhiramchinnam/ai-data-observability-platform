import pandas as pd
from lambda_functions.anomaly_detector.rules import detect_from_metrics
def test_detect_row_count_drop():
    current = pd.DataFrame([{"dataset_name":"orders","metric_name":"row_count","metric_value":100},{"dataset_name":"orders","metric_name":"duplicate_pct","metric_value":0.0},{"dataset_name":"orders","metric_name":"freshness_delay_minutes","metric_value":0.0},{"dataset_name":"orders","metric_name":"schema_match","metric_value":1}])
    historical = pd.DataFrame([{"dataset_name":"orders","metric_name":"row_count","metric_value":1000}])
    anomalies = detect_from_metrics(current, historical)
    assert any(a["anomaly_type"]=="row_count_drop" for a in anomalies)
