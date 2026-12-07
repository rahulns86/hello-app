import os
import socket

from flask import Flask, jsonify

app = Flask(__name__)

# Values come from environment variables, so Docker/Kubernetes can change
# them without touching the code.
VERSION = os.getenv("APP_VERSION", "v1")
GREETING = os.getenv("GREETING", "Hello")


@app.route("/")
def home():
    return jsonify(
        message=f"{GREETING} from Docker/Kubernetes!",
        version=VERSION,
        # In Docker this is the container ID; in Kubernetes it is the pod name.
        # Refresh in Kubernetes and watch it change between replicas.
        hostname=socket.gethostname(),
    )


@app.route("/health")
def health():
    # Kubernetes calls this to decide if the pod is alive / ready.
    return jsonify(status="ok")


if __name__ == "__main__":
    # Only used for local testing: python app.py
    app.run(host="0.0.0.0", port=5000)
