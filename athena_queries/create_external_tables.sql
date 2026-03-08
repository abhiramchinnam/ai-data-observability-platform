CREATE DATABASE IF NOT EXISTS ai_observability;

CREATE EXTERNAL TABLE IF NOT EXISTS ai_observability.data_quality_metrics (
  run_id string,
  dataset_name string,
  metric_name string,
  metric_value string,
  expected_threshold string,
  status string,
  recorded_at string
)
ROW FORMAT SERDE 'org.apache.hadoop.hive.serde2.OpenCSVSerde'
WITH SERDEPROPERTIES ("separatorChar" = ",", "quoteChar" = "\"")
LOCATION 's3://YOUR_BUCKET/metrics/data_quality_metrics/'
TBLPROPERTIES ('skip.header.line.count'='1');

CREATE EXTERNAL TABLE IF NOT EXISTS ai_observability.anomaly_events (
  anomaly_id string,
  dataset_name string,
  anomaly_type string,
  actual_value string,
  expected_value string,
  severity string,
  details string,
  run_id string,
  detected_at string
)
ROW FORMAT SERDE 'org.apache.hadoop.hive.serde2.OpenCSVSerde'
WITH SERDEPROPERTIES ("separatorChar" = ",", "quoteChar" = "\"")
LOCATION 's3://YOUR_BUCKET/metrics/anomaly_events/'
TBLPROPERTIES ('skip.header.line.count'='1');

CREATE EXTERNAL TABLE IF NOT EXISTS ai_observability.incident_reports (
  anomaly_id string,
  summary string,
  likely_cause string,
  business_impact string,
  recommendation string,
  severity string,
  generated_at string
)
ROW FORMAT SERDE 'org.apache.hadoop.hive.serde2.OpenCSVSerde'
WITH SERDEPROPERTIES ("separatorChar" = ",", "quoteChar" = "\"")
LOCATION 's3://YOUR_BUCKET/metrics/incident_reports/'
TBLPROPERTIES ('skip.header.line.count'='1');
