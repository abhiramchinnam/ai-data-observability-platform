SELECT dataset_name, anomaly_type, severity, count(*) AS cnt FROM ai_observability.anomaly_events GROUP BY 1,2,3 ORDER BY cnt DESC;
