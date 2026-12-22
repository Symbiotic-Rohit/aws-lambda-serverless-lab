# AWS Lambda & Serverless Lab

![AWS](https://img.shields.io/badge/AWS-Lambda%20%7C%20API%20Gateway%20%7C%20DynamoDB-orange)
![License](https://img.shields.io/badge/license-MIT-blue)
![CI](https://github.com/Symbiotic-Rohit/aws-lambda-serverless-lab/actions/workflows/ci.yml/badge.svg)

A hands-on project that builds a **serverless tasks API** with Amazon API Gateway, AWS Lambda (Python) and DynamoDB.

**Live demo page (GitHub Pages):** https://symbiotic-rohit.github.io/aws-lambda-serverless-lab/
Deploy the stack, paste your API URL into the page, and use the buttons to call your own API.

## Objectives

1. Understand serverless computing
2. Learn AWS Lambda fundamentals
3. Create and test a Lambda function
4. Learn Amazon API Gateway basics
5. Connect API Gateway with Lambda
6. Build a simple serverless API

## Architecture

```mermaid
flowchart LR
    Client((Client)) -->|HTTPS| APIGW["API Gateway<br/>HTTP API"]
    APIGW -->|GET /hello| L1["Lambda: hello"]
    APIGW -->|"/tasks routes"| L2["Lambda: tasks"]
    L2 --> DDB[("DynamoDB<br/>tasks table")]
    L1 -.logs.-> CW[CloudWatch Logs]
    L2 -.logs.-> CW
```

## API

| Method and path | Description |
|-----------------|-------------|
| `GET /hello?name=X` | Greeting from Lambda |
| `GET /tasks` | List tasks |
| `POST /tasks` | Create a task (`{"title": "..."}`) |
| `GET /tasks/{id}` | Get one task |
| `PUT /tasks/{id}` | Update `title` / `done` |
| `DELETE /tasks/{id}` | Delete a task |

## Repo layout

```
.
├── docs/                         Guides, one per objective + checklist
├── src/
│   ├── hello/handler.py          Greeting function
│   └── tasks/handler.py          Tasks CRUD function (DynamoDB)
├── tests/test_handlers.py        Unit tests (no AWS needed)
├── events/                       Sample events, also usable as Lambda test events
├── cloudformation/
│   ├── lambda-api.template       Infrastructure (code is injected)
│   └── lambda-api.yaml           Generated, deployable template
├── scripts/
│   ├── build_template.py         Builds the yaml from src/
│   ├── deploy-stack.sh           Deploy everything
│   ├── test-api.sh               Call every endpoint with curl
│   ├── invoke-lambda.sh          Invoke a function with a sample event
│   └── delete-stack.sh           Delete everything
├── website/index.html            Live demo page (calls your API)
└── .github/workflows/            CI and GitHub Pages
```

## Quick start

Prerequisites: an AWS account and AWS CLI v2 configured (`aws configure`). On Windows run `.sh` scripts in **Git Bash** (installed with Git).

```bash
./scripts/deploy-stack.sh     # creates the API, functions and table; prints ApiUrl
./scripts/test-api.sh         # tests every endpoint
./scripts/delete-stack.sh     # clean up when finished
```

Run the unit tests anywhere (no AWS needed):

```bash
pip install boto3
python -m unittest discover -s tests -v
```

Prefer the console? Follow [`docs/`](docs/) in order: create a function ([03](docs/03-create-test-lambda.md)), then connect it to API Gateway ([05](docs/05-connect-api-gateway-lambda.md)).

## Security notes

- Each function has its own IAM role; the tasks role can only access **its** DynamoDB table.
- The API is **public and has no authentication** (it is a lab). Add a JWT authorizer before real use.
- Throttling (10 req/s) limits accidental cost.
- Delete the stack when you are done.

## Author

Created by **Rohit Kumar**
GitHub: [@Symbiotic-Rohit](https://github.com/Symbiotic-Rohit)

## License

MIT, see [LICENSE](LICENSE).
