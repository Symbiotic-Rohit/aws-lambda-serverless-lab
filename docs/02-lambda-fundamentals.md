# 2. AWS Lambda fundamentals

A **Lambda function** is your code plus its configuration. AWS runs it when an event arrives.

## The handler
```python
def handler(event, context):
    return {"statusCode": 200, "body": "hello"}
```
| Part | Meaning |
|------|---------|
| `event` | Input data, a dict. For API Gateway it holds the HTTP method, path, query string, headers and body |
| `context` | Runtime info: request id, function name, time remaining |
| return value | The response. For API Gateway, a dict with `statusCode`, `headers`, `body` |

## Key settings
| Setting | What it does | This lab |
|---------|--------------|----------|
| Runtime | Language version | Python 3.12 |
| Memory | 128 MB - 10 GB, CPU scales with it | 128 MB |
| Timeout | Max run time, up to 15 min | 5 s (hello), 10 s (tasks) |
| Execution role | IAM role the function runs as | One role per function |
| Environment variables | Configuration for the code | `TABLE_NAME` |

## Execution lifecycle
1. **Cold start:** AWS creates an environment and loads your code (adds some latency).
2. **Invoke:** your handler runs.
3. **Warm reuse:** the environment is kept for a while, so later calls are faster. Code outside the handler (like the boto3 client) runs once per environment.

## Invocation types
- **Synchronous** (API Gateway): the caller waits for the response.
- **Asynchronous** (S3, SNS): Lambda queues the event and retries on failure.
- **Poll-based** (SQS, DynamoDB streams): Lambda reads batches.

## Permissions: two directions
- **Execution role:** what the function may do (e.g. write to DynamoDB).
- **Resource policy:** who may invoke the function (e.g. API Gateway).

## Pricing
You pay per request and per GB-second of runtime. The monthly free tier includes 1 million requests and 400,000 GB-seconds.

## Logs
Everything you `print()` goes to **CloudWatch Logs** in the group `/aws/lambda/<function-name>`.
