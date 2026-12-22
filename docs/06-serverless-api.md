# 6. Build a simple serverless API

The finished project is a **tasks API**: create, read, update and delete tasks stored in DynamoDB.

```mermaid
flowchart LR
    Client((Client)) -->|HTTPS| APIGW["API Gateway<br/>HTTP API"]
    APIGW -->|GET /hello| L1["Lambda: hello"]
    APIGW -->|"/tasks routes"| L2["Lambda: tasks"]
    L2 --> DDB[("DynamoDB<br/>tasks table")]
    L1 -.logs.-> CW[CloudWatch Logs]
    L2 -.logs.-> CW
```

## Endpoints
| Method and path | What it does | Success |
|-----------------|--------------|---------|
| `GET /hello?name=X` | Greeting from Lambda | 200 |
| `GET /tasks` | List tasks (first 50) | 200 |
| `POST /tasks` | Create a task, body `{"title": "..."}` | 201 |
| `GET /tasks/{id}` | Get one task | 200 / 404 |
| `PUT /tasks/{id}` | Update `title` and/or `done` | 200 / 400 / 404 |
| `DELETE /tasks/{id}` | Delete a task | 204 / 404 |

A task looks like:
```json
{ "id": "uuid", "title": "Learn AWS Lambda", "done": false, "createdAt": "2026-12-22T10:00:00Z" }
```

## Deploy
Requirements: AWS CLI v2 and `aws configure`. On Windows use **Git Bash**.

```bash
./scripts/deploy-stack.sh      # creates everything, prints ApiUrl
./scripts/test-api.sh          # calls every endpoint with curl
```
Or in the console: CloudFormation -> **Create stack** -> upload `cloudformation/lambda-api.yaml` -> acknowledge IAM role creation.

## Try it by hand
```bash
API=https://<api-id>.execute-api.<region>.amazonaws.com
curl -X POST "$API/tasks" -H "Content-Type: application/json" -d '{"title":"Learn AWS Lambda"}'
curl "$API/tasks"
curl -X PUT "$API/tasks/<id>" -H "Content-Type: application/json" -d '{"done": true}'
curl -X DELETE "$API/tasks/<id>"
```
You can also paste the `ApiUrl` into the [live demo page](../website/index.html) and use the buttons.

## Security and design choices
- **Least privilege:** the tasks function can only Get/Put/Delete/Scan **its own table**; the hello function has no data access.
- **Throttling** on the stage (10 req/s, burst 20) limits runaway cost.
- **Input validation** returns 400 for bad titles or invalid JSON.
- **Public API on purpose:** there is no authentication, so anyone with the URL can add tasks. Add a JWT authorizer (Cognito) before real use.
- `GET /tasks` uses a DynamoDB **Scan** with a limit, which is fine for a lab but should become a Query with an index for real data.
- Inline code in CloudFormation is limited to 4096 characters; for larger projects package the code (AWS SAM or a zip in S3).

## How the template is built
`cloudformation/lambda-api.template` contains the infrastructure. `scripts/build_template.py` inserts the code from `src/` to produce `cloudformation/lambda-api.yaml`. If you edit `src/`, run:
```bash
python scripts/build_template.py
```
CI fails if the generated file is out of date.

## Next steps
- Add authentication (Cognito JWT authorizer).
- Use AWS SAM or CDK for packaging and local testing.
- Add a custom domain, X-Ray tracing and CloudWatch alarms.
- Trigger Lambda from other sources (S3 upload, SQS, EventBridge schedule).
