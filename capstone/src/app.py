import logging, os
from flask import Flask, jsonify, request
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
log = logging.getLogger("devops-app")

app = Flask(__name__)
VERSION = os.getenv("APP_VERSION", "1.0")
REQUESTS = Counter("app_requests_total", "Total requests", ["endpoint"])
tasks = []

@app.route("/")
def home():
    REQUESTS.labels("/").inc()
    log.info("home page requested")
    return jsonify(message="Hello from DevOps Capstone", version=VERSION)

@app.route("/health")
def health():
    return jsonify(status="ok")

@app.route("/tasks", methods=["GET", "POST"])
def task_list():
    REQUESTS.labels("/tasks").inc()
    if request.method == "POST":
        data = request.get_json(silent=True) or {}
        tasks.append(data.get("title", "untitled"))
        log.info("task added: %s", tasks[-1])
        return jsonify(tasks=tasks), 201
    return jsonify(tasks=tasks)

@app.route("/metrics")
def metrics():
    return generate_latest(), 200, {"Content-Type": CONTENT_TYPE_LATEST}
