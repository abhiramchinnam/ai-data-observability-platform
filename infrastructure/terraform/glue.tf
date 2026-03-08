resource "aws_glue_catalog_database" "db" { name = "ai_observability" }
resource "aws_glue_job" "bronze_job" {
  name = "${var.project_name}-bronze-job"
  role_arn = aws_iam_role.glue_role.arn
  command { script_location = "s3://${var.bucket_name}/scripts/bronze_ingestion_job.py" python_version = "3" }
  glue_version = "4.0"
  number_of_workers = 2
  worker_type = "G.1X"
}
resource "aws_glue_job" "silver_job" {
  name = "${var.project_name}-silver-job"
  role_arn = aws_iam_role.glue_role.arn
  command { script_location = "s3://${var.bucket_name}/scripts/silver_transform_job.py" python_version = "3" }
  glue_version = "4.0"
  number_of_workers = 2
  worker_type = "G.1X"
}
resource "aws_glue_job" "quality_job" {
  name = "${var.project_name}-quality-job"
  role_arn = aws_iam_role.glue_role.arn
  command { script_location = "s3://${var.bucket_name}/scripts/data_quality_job.py" python_version = "3" }
  glue_version = "4.0"
  number_of_workers = 2
  worker_type = "G.1X"
}
