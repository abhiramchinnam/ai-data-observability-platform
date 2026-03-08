#!/usr/bin/env bash
set -euo pipefail
mkdir -p infrastructure/terraform/builds
cd lambda_functions/anomaly_detector && zip -r ../../infrastructure/terraform/builds/anomaly_detector.zip .
cd ../incident_explainer && zip -r ../../infrastructure/terraform/builds/incident_explainer.zip .
cd ../alert_notifier && zip -r ../../infrastructure/terraform/builds/alert_notifier.zip .
