resource "aws_s3_bucket" "data_lake" { bucket = var.bucket_name }
resource "aws_s3_bucket_versioning" "data_lake_versioning" {
  bucket = aws_s3_bucket.data_lake.id
  versioning_configuration { status = "Enabled" }
}
