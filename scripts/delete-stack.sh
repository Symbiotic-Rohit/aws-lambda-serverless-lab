#!/bin/bash
# Delete everything the stack created (API, Lambdas, table, roles, logs).
set -euo pipefail

STACK="${STACK_NAME:-aws-lambda-serverless-lab}"
REGION="${AWS_REGION:-us-east-1}"

aws cloudformation delete-stack --region "$REGION" --stack-name "$STACK"
aws cloudformation wait stack-delete-complete --region "$REGION" --stack-name "$STACK"
echo "Stack deleted."
