#!/bin/bash
# Call every endpoint of the deployed API with curl.
set -euo pipefail

STACK="${STACK_NAME:-aws-lambda-serverless-lab}"
REGION="${AWS_REGION:-us-east-1}"

API="$(aws cloudformation describe-stacks --region "$REGION" --stack-name "$STACK" \
  --query "Stacks[0].Outputs[?OutputKey=='ApiUrl'].OutputValue" --output text)"
echo "API: $API"
JSON='Content-Type: application/json'

echo; echo "1) GET /hello?name=Rohit"
curl -s -w '\n(HTTP %{http_code})\n' "$API/hello?name=Rohit"

echo; echo "2) POST /tasks"
CREATED="$(curl -s -X POST "$API/tasks" -H "$JSON" -d '{"title":"Learn AWS Lambda"}')"
echo "$CREATED"
ID="$(echo "$CREATED" | sed -n 's/.*"id": *"\([^"]*\)".*/\1/p')"
[ -n "$ID" ] || { echo "Could not read the task id; is the API deployed?"; exit 1; }

echo; echo "3) GET /tasks"
curl -s -w '\n(HTTP %{http_code})\n' "$API/tasks"

echo; echo "4) GET /tasks/$ID"
curl -s -w '\n(HTTP %{http_code})\n' "$API/tasks/$ID"

echo; echo "5) PUT /tasks/$ID  (mark done)"
curl -s -w '\n(HTTP %{http_code})\n' -X PUT "$API/tasks/$ID" -H "$JSON" -d '{"done":true}'

echo; echo "6) DELETE /tasks/$ID"
curl -s -o /dev/null -w '(HTTP %{http_code}, expected 204)\n' -X DELETE "$API/tasks/$ID"

echo; echo "7) GET /tasks/$ID again (should be 404)"
curl -s -w '\n(HTTP %{http_code})\n' "$API/tasks/$ID"
