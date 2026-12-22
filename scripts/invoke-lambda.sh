#!/bin/bash
# Invoke a deployed function directly (no API Gateway) with a sample event.
# Usage: ./scripts/invoke-lambda.sh <hello|tasks> <events/file.json>
set -euo pipefail

NAME="${1:?Usage: $0 <hello|tasks> <events/file.json>}"
EVENT="${2:?Usage: $0 <hello|tasks> <events/file.json>}"
REGION="${AWS_REGION:-us-east-1}"

aws lambda invoke \
  --region "$REGION" \
  --function-name "lambda-lab-$NAME" \
  --cli-binary-format raw-in-base64-out \
  --payload "file://$EVENT" \
  --log-type Tail \
  --query 'LogResult' --output text \
  /tmp/lambda-response.json | base64 --decode
echo
echo "Response:"
cat /tmp/lambda-response.json
echo
