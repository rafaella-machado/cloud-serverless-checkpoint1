import json

def lambda_handler(event, context):
    path = event.get("rawPath") or event.get("path", "/")

    if path == "/":
        return {"statusCode": 200, "body": json.dumps({"message": "Checkpoint 1 - OK", "status": "success"})}
    elif path == "/health":
        return {"statusCode": 200, "body": json.dumps({"status": "ok"})}
    else:
        return {"statusCode": 404, "body": "Not Found"}
