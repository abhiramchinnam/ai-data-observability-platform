resource "aws_lambda_function" "anomaly_detector" {
  function_name = "${var.project_name}-anomaly-detector"
  role = aws_iam_role.lambda_role.arn
  handler = "lambda_function.lambda_handler"
  runtime = "python3.11"
  filename = "builds/anomaly_detector.zip"
  source_code_hash = filebase64sha256("builds/anomaly_detector.zip")
  timeout = 60
}
resource "aws_lambda_function" "incident_explainer" {
  function_name = "${var.project_name}-incident-explainer"
  role = aws_iam_role.lambda_role.arn
  handler = "lambda_function.lambda_handler"
  runtime = "python3.11"
  filename = "builds/incident_explainer.zip"
  source_code_hash = filebase64sha256("builds/incident_explainer.zip")
  timeout = 120
}
resource "aws_lambda_function" "alert_notifier" {
  function_name = "${var.project_name}-alert-notifier"
  role = aws_iam_role.lambda_role.arn
  handler = "lambda_function.lambda_handler"
  runtime = "python3.11"
  filename = "builds/alert_notifier.zip"
  source_code_hash = filebase64sha256("builds/alert_notifier.zip")
  timeout = 60
}
