# 5. Connect API Gateway with Lambda

Use the `hello-function` from [step 3](03-create-test-lambda.md).

## Console steps
1. Open **API Gateway** -> **Create API** -> **HTTP API** -> **Build**.
2. **Integrations -> Add integration:** type **Lambda**, choose your region and `hello-function`.
3. **API name:** `hello-api`. Click **Next**.
4. **Routes:** method `GET`, resource path `/hello`, target `hello-function`. Click **Next**.
5. **Stages:** keep `$default` with *Auto-deploy* on. **Next**, then **Create**.
6. Copy the **Invoke URL** shown on the API page.

The console automatically adds the permission that lets API Gateway invoke your function.

## Test it
```bash
curl "https://<api-id>.execute-api.<region>.amazonaws.com/hello?name=Rohit"
```
or open the URL in a browser. You should get `{"message": "Hello, Rohit!"}`.

## What happened behind the scenes
1. API Gateway created an **integration** (route -> function).
2. It added a **resource-based policy** on the function allowing `apigateway.amazonaws.com` to invoke it.
3. The `$default` stage published the API automatically.

## Troubleshooting
| Symptom | Likely cause |
|---------|--------------|
| `{"message":"Not Found"}` | Route path or method does not match (check `/hello`) |
| `{"message":"Internal Server Error"}` | Function threw an error or returned a wrong format. Check CloudWatch logs |
| `500` with no logs | API Gateway lacks permission to invoke the function |
| Browser CORS error | Enable CORS on the API (this lab's template does) |

In this repo, CloudFormation creates the same wiring for you: see `HttpApi`, `HelloIntegration`, `HelloRoute` and `HelloInvokePermission` in `cloudformation/lambda-api.yaml`.
