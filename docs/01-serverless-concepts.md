# 1. Understand serverless computing

**Serverless** does not mean "no servers". It means you do not provision, patch or scale servers: the cloud provider does it and you pay only for what you use.

| | Traditional server (EC2) | Serverless (Lambda) |
|--|--------------------------|---------------------|
| You manage | OS, patches, scaling, capacity | Only your code and configuration |
| Billing | Per hour while running (even idle) | Per request and per millisecond of execution |
| Scaling | You set up Auto Scaling | Automatic, from zero to thousands |
| Idle cost | You still pay | **Zero** |

## Core ideas
- **Event-driven:** code runs in response to an event (an HTTP request, a file upload, a schedule, a queue message).
- **Stateless:** each invocation is independent; keep state in a database such as DynamoDB.
- **Short-lived:** a Lambda invocation runs at most 15 minutes.
- **Managed services as building blocks:** API Gateway + Lambda + DynamoDB, with no server in the picture.

## AWS serverless services used in this lab
| Service | Role |
|---------|------|
| API Gateway | Public HTTPS front door, routes requests |
| Lambda | Runs the Python code |
| DynamoDB | Stores tasks (on-demand billing) |
| CloudWatch Logs | Collects function logs |
| IAM | Defines what each function may access |

## Good fit / poor fit
- **Good:** APIs, webhooks, scheduled jobs, file processing, spiky or unpredictable traffic.
- **Poor:** long-running jobs over 15 minutes, constant very high load (a container may be cheaper), latency-critical code where cold starts matter.
