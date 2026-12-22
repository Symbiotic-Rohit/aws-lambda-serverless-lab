# 4. Amazon API Gateway basics

**API Gateway** is a managed service that publishes HTTP endpoints and forwards requests to backends such as Lambda.

## API types
| Type | Use it for |
|------|-----------|
| **HTTP API** | Simple, fast, cheapest. Used in this lab |
| REST API | More features: API keys, usage plans, request validation, caching |
| WebSocket API | Real-time two-way apps (chat) |

## Building blocks
| Term | Meaning |
|------|---------|
| Route | Method + path, e.g. `GET /tasks` or `GET /tasks/{id}` |
| Integration | The backend a route calls (here a Lambda function) |
| Stage | A deployment of the API, e.g. `$default`, `prod` |
| Invoke URL | `https://<api-id>.execute-api.<region>.amazonaws.com` |
| Path parameter | A variable in the path, e.g. `{id}` |

## What API Gateway gives you
- HTTPS endpoint with no server to run.
- **CORS** settings so browsers can call the API from another site.
- **Throttling** (this lab limits to 10 requests/second, burst 20).
- **Authorization** options: IAM, JWT/Cognito, Lambda authorizers.
- Access logs and CloudWatch metrics.

## Request flow in this lab
```
Browser -> https://<id>.execute-api... /tasks
        -> API Gateway matches route "GET /tasks"
        -> invokes Lambda "lambda-lab-tasks" with an event (payload format 2.0)
        -> Lambda returns {statusCode, headers, body}
        -> API Gateway sends it back as the HTTP response
```

## Proxy integration
With **AWS_PROXY**, API Gateway passes the whole request to Lambda and returns whatever Lambda returns. Your function decides the status code, which is why handlers return `statusCode`, `headers` and `body`.
