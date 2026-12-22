import json


def handler(event, context):
    """Return a greeting and show what Lambda passes in as event and context."""
    params = event.get("queryStringParameters") or {}
    name = (params.get("name") or "world").strip()[:50] or "world"
    print(json.dumps({"requestId": context.aws_request_id, "path": event.get("rawPath")}))
    body = {
        "message": f"Hello, {name}! This response came from AWS Lambda.",
        "requestId": context.aws_request_id,
        "functionName": context.function_name,
        "remainingTimeMs": context.get_remaining_time_in_millis(),
    }
    return {
        "statusCode": 200,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps(body),
    }
