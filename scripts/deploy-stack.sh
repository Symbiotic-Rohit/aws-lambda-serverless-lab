#!/bin/bash
# Deploy the whole lab (API Gateway + 2 Lambdas + DynamoDB) with CloudFormation.
# Run in Git Bash, WSL, or Linux/macOS. Needs AWS CLI v2 configured.
set -euo pipefail

STACK="${STACK_NAME:-aws-lambda-serverless-lab}"
REGION="${AWS_REGION:-us-east-1}"

aws cloudformation deploy \
  --region "$REGION" \
  --stack-name "$STACK" \
  --template-file cloudformation/lambda-api.yaml \
  --capabilities CAPABILITY_IAM

aws cloudformation describe-stacks --region "$REGION" --stack-name "$STACK" \
  --query 'Stacks[0].Outputs' --output table
echo "Try it: ./scripts/test-api.sh"
