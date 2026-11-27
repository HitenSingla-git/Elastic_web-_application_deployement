"""
Elastic Web Application - demo app for AWS Auto Scaling.

Routes
  /            Web UI (shows which EC2 instance served you)
  /health      ALB health check
  /api/info    Instance metadata (id, AZ)
  /load        CPU-heavy endpoint used to trigger auto scaling
  /api/tasks   Simple CRUD stored in DynamoDB (or memory when running locally)
"""
import os
import time
import uuid
import urllib.request

from flask import Flask, jsonify, request, render_template

app = Flask(__name__)

USE_DYNAMODB = os.getenv("USE_DYNAMODB", "false").lower() == "true"
TABLE_NAME = os.getenv("TABLE_NAME", "cloudproject-tasks")
REGION = os.getenv("AWS_REGION", "ap-south-1")

# ---------------------------------------------------------------- metadata
_meta_cache = {}


def _imds(path):
    """Read EC2 instance metadata using IMDSv2. Returns None if not on EC2."""
    try:
        token_req = urllib.request.Request(
            "http://169.254.169.254/latest/api/token",
            method="PUT",
            headers={"X-aws-ec2-metadata-token-ttl-seconds": "300"},
        )
        token = urllib.request.urlopen(token_req, timeout=1).read().decode()
        req = urllib.request.Request(
            f"http://169.254.169.254/latest/meta-data/{path}",
            headers={"X-aws-ec2-metadata-token": token},
        )
        return urllib.request.urlopen(req, timeout=1).read().decode()
    except Exception:
        return None


def instance_info():
    if not _meta_cache:
        _meta_cache["instance_id"] = _imds("instance-id") or "local-dev"
        _meta_cache["az"] = _imds("placement/availability-zone") or "local"
    return _meta_cache


# ---------------------------------------------------------------- storage
class MemoryStore:
    def __init__(self):
        self.items = {}

    def list(self):
        return sorted(self.items.values(), key=lambda t: t["created"])

    def add(self, title):
        item = {"id": uuid.uuid4().hex[:8], "title": title,
                "done": False, "created": int(time.time())}
        self.items[item["id"]] = item
        return item

    def toggle(self, task_id):
        if task_id in self.items:
            self.items[task_id]["done"] = not self.items[task_id]["done"]
            return self.items[task_id]

    def delete(self, task_id):
        self.items.pop(task_id, None)


class DynamoStore:
    def __init__(self):
        import boto3
        self.table = boto3.resource("dynamodb", region_name=REGION).Table(TABLE_NAME)

    def list(self):
        items = self.table.scan().get("Items", [])
        for i in items:
            i["created"] = int(i["created"])
        return sorted(items, key=lambda t: t["created"])

    def add(self, title):
        item = {"id": uuid.uuid4().hex[:8], "title": title,
                "done": False, "created": int(time.time())}
        self.table.put_item(Item=item)
        return item

    def toggle(self, task_id):
        resp = self.table.get_item(Key={"id": task_id})
        item = resp.get("Item")
        if not item:
            return None
        item["done"] = not item["done"]
        self.table.put_item(Item=item)
        item["created"] = int(item["created"])
        return item

    def delete(self, task_id):
        self.table.delete_item(Key={"id": task_id})


store = DynamoStore() if USE_DYNAMODB else MemoryStore()


# ---------------------------------------------------------------- routes
@app.route("/")
def index():
    return render_template("index.html", info=instance_info())


@app.route("/health")
def health():
    return "OK", 200


@app.route("/api/info")
def info():
    return jsonify(instance_info())


@app.route("/load")
def load():
    """Burn CPU for ?seconds=N (default 1, max 10) to trigger scaling."""
    try:
        seconds = min(float(request.args.get("seconds", 1)), 10)
    except ValueError:
        seconds = 1
    end = time.time() + seconds
    n = 0
    while time.time() < end:  # busy loop: pure CPU work
        n += sum(i * i for i in range(2000))
    return jsonify({"instance_id": instance_info()["instance_id"],
                    "burned_seconds": seconds})


@app.route("/api/tasks", methods=["GET", "POST"])
def tasks():
    if request.method == "POST":
        title = (request.get_json(silent=True) or {}).get("title", "").strip()
        if not title:
            return jsonify({"error": "title required"}), 400
        return jsonify(store.add(title)), 201
    return jsonify(store.list())


@app.route("/api/tasks/<task_id>", methods=["PUT", "DELETE"])
def task_item(task_id):
    if request.method == "PUT":
        item = store.toggle(task_id)
        return (jsonify(item), 200) if item else (jsonify({"error": "not found"}), 404)
    store.delete(task_id)
    return "", 204


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 5000)), debug=True)
