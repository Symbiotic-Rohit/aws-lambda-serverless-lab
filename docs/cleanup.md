# Cleanup

Lambda, API Gateway and DynamoDB (on-demand) cost almost nothing when idle, but clean up anyway.

## CloudFormation deployment
```bash
./scripts/delete-stack.sh
```
This removes the API, both functions, their roles and log groups, and the DynamoDB table.

## If you built the hello API by hand
1. API Gateway -> select `hello-api` -> **Actions -> Delete**.
2. Lambda -> select `hello-function` -> **Actions -> Delete**.
3. CloudWatch -> Log groups -> delete `/aws/lambda/hello-function`.
4. IAM -> Roles -> delete the role named `hello-function-role-...`.
