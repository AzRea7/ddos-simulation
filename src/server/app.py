# src/server/app.py

import logging
import time
from typing import Any, Dict

from flask import Flask, request, abort, jsonify

from .rate_limiter import rate_limiter

# Toggle this to quickly enable/disable mitigation for your experiments.
ENABLE_RATE_LIMITING: bool = True

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s - %(message)s",
)

logger = logging.getLogger("ddos_server")

app = Flask(__name__)


@app.before_request
def apply_rate_limiting() -> None:
    """
    Called before every request.
    If rate limiting is enabled and the client exceeds the limit,
    abort with HTTP 429 (Too Many Requests).
    """
    if not ENABLE_RATE_LIMITING:
        return

    client_ip = request.remote_addr or "unknown"
    allowed = rate_limiter.is_allowed(client_ip)

    if not allowed:
        logger.warning("Rate limit exceeded for IP %s", client_ip)
        abort(429, description="Too Many Requests (rate limited)")


@app.route("/", methods=["GET"])
def index() -> str:
    """
    Simple, fast endpoint.
    """
    client_ip = request.remote_addr or "unknown"
    logger.info("Index requested from %s", client_ip)
    return "Hello, this is the target server."


@app.route("/heavy", methods=["GET"])
def heavy() -> str:
    """
    Simulates a heavier request to make DDoS-like load visible.
    """
    client_ip = request.remote_addr or "unknown"
    start = time.time()

    # Simulate CPU / I/O work
    time.sleep(0.1)  # 100 ms per request

    duration = (time.time() - start) * 1000.0
    logger.info("Heavy request from %s took %.2f ms", client_ip, duration)

    return f"Processed heavy request in {duration:.2f} ms."


@app.route("/status", methods=["GET"])
def status() -> Dict[str, Any]:
    """
    Health/status endpoint.
    """
    client_ip = request.remote_addr or "unknown"
    logger.info("Status check from %s", client_ip)
    return jsonify({"status": "OK", "client_ip": client_ip})


if __name__ == "__main__":
    # Run as a module: python -m src.server.app
    logger.info("Starting Flask server on http://0.0.0.0:5000")
    app.run(host="0.0.0.0", port=5000)
