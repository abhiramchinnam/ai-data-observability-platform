output "bucket_name" { value = aws_s3_bucket.data_lake.bucket }
output "glue_database_name" { value = aws_glue_catalog_database.db.name }
output "alerts_topic_arn" { value = aws_sns_topic.alerts.arn }
