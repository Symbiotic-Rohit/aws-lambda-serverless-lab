import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load(name, rel):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


hello = load("hello_handler", "src/hello/handler.py")
tasks = load("tasks_handler", "src/tasks/handler.py")


class Ctx:
    aws_request_id = "req-123"
    function_name = "lab-hello"

    def get_remaining_time_in_millis(self):
        return 4000


class FakeTable:
    """Minimal in-memory stand-in for a DynamoDB table."""

    def __init__(self):
        self.items = {}

    def put_item(self, Item):
        self.items[Item["id"]] = dict(Item)

    def get_item(self, Key):
        item = self.items.get(Key["id"])
        return {"Item": dict(item)} if item else {}

    def delete_item(self, Key):
        self.items.pop(Key["id"], None)

    def scan(self, **kwargs):
        return {"Items": [dict(i) for i in self.items.values()]}


def event(route, task_id=None, body=None):
    e = {"routeKey": route, "pathParameters": {"id": task_id} if task_id else None}
    if body is not None:
        e["body"] = body if isinstance(body, str) else json.dumps(body)
    return e


def load_event(name):
    return json.loads((ROOT / "events" / name).read_text(encoding="utf-8"))


class HelloTests(unittest.TestCase):
    def test_default_name(self):
        resp = hello.handler({}, Ctx())
        self.assertEqual(resp["statusCode"], 200)
        self.assertIn("Hello, world!", json.loads(resp["body"])["message"])

    def test_sample_event(self):
        resp = hello.handler(load_event("hello.json"), Ctx())
        body = json.loads(resp["body"])
        self.assertIn("Hello, Rohit!", body["message"])
        self.assertEqual(body["requestId"], "req-123")

    def test_long_name_is_trimmed(self):
        resp = hello.handler({"queryStringParameters": {"name": "x" * 500}}, Ctx())
        self.assertLessEqual(len(json.loads(resp["body"])["message"]), 120)


class TasksTests(unittest.TestCase):
    def setUp(self):
        tasks._table = FakeTable()

    def create(self, title="Write tests"):
        return json.loads(tasks.handler(event("POST /tasks", body={"title": title}), None)["body"])

    def test_create_and_list(self):
        created = self.create()
        self.assertFalse(created["done"])
        resp = tasks.handler(event("GET /tasks"), None)
        data = json.loads(resp["body"])
        self.assertEqual(data["count"], 1)
        self.assertEqual(data["tasks"][0]["id"], created["id"])

    def test_sample_events(self):
        resp = tasks.handler(load_event("create-task.json"), None)
        self.assertEqual(resp["statusCode"], 201)
        resp = tasks.handler(load_event("list-tasks.json"), None)
        self.assertEqual(json.loads(resp["body"])["count"], 1)

    def test_title_required(self):
        for bad in ({"title": ""}, {"title": "   "}, {}, {"title": "x" * 201}):
            resp = tasks.handler(event("POST /tasks", body=bad), None)
            self.assertEqual(resp["statusCode"], 400)

    def test_invalid_json_body(self):
        resp = tasks.handler(event("POST /tasks", body="{not json"), None)
        self.assertEqual(resp["statusCode"], 400)

    def test_get_one_and_404(self):
        created = self.create()
        ok = tasks.handler(event("GET /tasks/{id}", created["id"]), None)
        self.assertEqual(ok["statusCode"], 200)
        missing = tasks.handler(event("GET /tasks/{id}", "nope"), None)
        self.assertEqual(missing["statusCode"], 404)

    def test_update(self):
        created = self.create()
        resp = tasks.handler(event("PUT /tasks/{id}", created["id"], {"done": True, "title": "New"}), None)
        data = json.loads(resp["body"])
        self.assertTrue(data["done"])
        self.assertEqual(data["title"], "New")
        bad = tasks.handler(event("PUT /tasks/{id}", created["id"], {"title": ""}), None)
        self.assertEqual(bad["statusCode"], 400)

    def test_delete(self):
        created = self.create()
        resp = tasks.handler(event("DELETE /tasks/{id}", created["id"]), None)
        self.assertEqual(resp["statusCode"], 204)
        self.assertNotIn("body", resp)
        again = tasks.handler(event("DELETE /tasks/{id}", created["id"]), None)
        self.assertEqual(again["statusCode"], 404)

    def test_unknown_route(self):
        resp = tasks.handler(event("PATCH /tasks"), None)
        self.assertEqual(resp["statusCode"], 404)


if __name__ == "__main__":
    unittest.main()
