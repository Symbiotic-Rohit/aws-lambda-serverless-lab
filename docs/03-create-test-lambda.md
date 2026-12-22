# 3. Create and test a Lambda function

## Create it in the console
1. Open **Lambda** -> **Create function** -> **Author from scratch**.
2. **Function name:** `hello-function`
3. **Runtime:** Python 3.12, **Architecture:** x86_64.
4. Leave *Create a new role with basic Lambda permissions* selected.
5. **Create function.**

## Add the code
In the **Code** tab, replace `lambda_function.py` with:

```python
import json


def lambda_handler(event, context):
    name = (event.get("queryStringParameters") or {}).get("name", "world")
    print("Request id:", context.aws_request_id)
    return {
        "statusCode": 200,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps({"message": f"Hello, {name}!"}),
    }
```
Click **Deploy**. The default handler setting is `lambda_function.lambda_handler`, which matches this code.

## Test it
1. Click **Test** -> **Create new test event**.
2. **Event name:** `hello-test`, and paste the sample from [`events/hello.json`](../events/hello.json).
3. **Save**, then **Test**.
4. You should see `Status: Succeeded` and a response containing `Hello, Rohit!`.
5. Open the **Execution results** log lines: *Duration*, *Billed Duration* and *Max memory used*.

## Look at the logs
**Monitor** tab -> **View CloudWatch logs** -> latest log stream. You will see your `print()` output.

## Experiments
- Change the test event name and test again.
- Make the code `raise Exception("boom")` and see how errors appear.
- Set the timeout to 1 second and add `import time; time.sleep(3)` to see a timeout.

## From the CLI
```bash
./scripts/invoke-lambda.sh hello events/hello.json    # after deploying the stack
```

## Run the same code on your laptop
```bash
python -m unittest discover -s tests -v
```
The tests call the handlers directly, with no AWS needed.
