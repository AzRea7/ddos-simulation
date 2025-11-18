# DDoS Simulation Lab (Python + Flask + Locust)

This project simulates a DDoS-style load against a local Flask web server
and demonstrates a simple rate-limiting mitigation strategy.

## Project Structure

- `src/server/app.py` – Flask server with endpoints:
  - `/` – light endpoint
  - `/heavy` – simulates expensive work
  - `/status` – health check
- `src/server/rate_limiter.py` – per-IP sliding-window rate limiter
- `src/load_test/locustfile.py` – Locust load test simulating many clients
- `scripts/` – helper scripts to run server and Locust
- `docs/` – report notes and diagrams

## Setup

```bash
# From project root
python -m venv venv
# Windows PowerShell
.\venv\Scripts\activate
# or WSL / Linux / macOS
source venv/bin/activate

pip install -r requirements.txt
