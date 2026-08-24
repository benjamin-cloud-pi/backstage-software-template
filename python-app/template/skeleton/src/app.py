from flask import Flask, jsonify
import os

app = Flask(__name__)

SERVICE_NAME = "${{ values.name }}"
PORT = int(os.environ.get("PORT", ${{ values.port }}))


@app.route("/")
def root():
    return jsonify({"service": SERVICE_NAME, "status": "running"})


@app.route("/health")
def health():
    return jsonify({"status": "healthy"})


@app.route("/api/v1/health")
def api_health():
    return jsonify({"status": "healthy"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=PORT)
