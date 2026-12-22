import json
import os
import time
import uuid

import boto3

_table = None


def get_table():
    global _table
    if _table is None:
        _table = boto3.resource("dynamodb").Table(os.environ["TABLE_NAME"])
    return _table


def respond(status, body=None):
    resp = {"statusCode": status, "headers": {"Content-Type": "application/json"}}
    if body is not None:
        resp["body"] = json.dumps(body)
    return resp


def parse_body(event):
    try:
        data = json.loads(event.get("body") or "{}")
    except ValueError:
        return None
    return data if isinstance(data, dict) else None


def clean_title(value):
    title = str(value).strip()
    return title if 0 < len(title) <= 200 else None


def handler(event, context):
    route = event.get("routeKey", "")
    task_id = (event.get("pathParameters") or {}).get("id")
    table = get_table()

    if route == "GET /tasks":
        items = table.scan(Limit=50).get("Items", [])
        items.sort(key=lambda i: i["createdAt"])
        return respond(200, {"tasks": items, "count": len(items)})

    if route == "POST /tasks":
        data = parse_body(event)
        title = clean_title((data or {}).get("title", ""))
        if not title:
            return respond(400, {"error": "title is required (1-200 characters)"})
        item = {
            "id": str(uuid.uuid4()),
            "title": title,
            "done": False,
            "createdAt": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        }
        table.put_item(Item=item)
        return respond(201, item)

    if route in ("GET /tasks/{id}", "PUT /tasks/{id}", "DELETE /tasks/{id}") and task_id:
        item = table.get_item(Key={"id": task_id}).get("Item")
        if not item:
            return respond(404, {"error": "task not found"})
        if route == "GET /tasks/{id}":
            return respond(200, item)
        if route == "DELETE /tasks/{id}":
            table.delete_item(Key={"id": task_id})
            return respond(204)
        data = parse_body(event)
        if data is None:
            return respond(400, {"error": "body must be a JSON object"})
        if "title" in data:
            title = clean_title(data["title"])
            if not title:
                return respond(400, {"error": "title must be 1-200 characters"})
            item["title"] = title
        if "done" in data:
            item["done"] = bool(data["done"])
        table.put_item(Item=item)
        return respond(200, item)

    return respond(404, {"error": "route not found"})
