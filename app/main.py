"""Tiny demo service used to show security scanning in CI."""
import subprocess

from flask import Flask, jsonify, request

app = Flask(__name__)


@app.get("/health")
def health():
    return jsonify(status="ok")


@app.get("/greet")
def greet():
    name = request.args.get("name", "world")[:50]
    return jsonify(message=f"hello {name}")


@app.get("/uptime")
def uptime():
    # INTENTIONAL demo finding: shell=True is flagged by Bandit (B602/B603 family).
    # The command is a fixed string, so it is low risk, which makes it a good triage example.
    out = subprocess.run("uptime", shell=True, capture_output=True, text=True, check=False)
    return jsonify(uptime=out.stdout.strip())


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8000)
