# scripts/run_locust.ps1

param(
    [string]$Host = "http://localhost:5000"
)

Write-Host "Activating venv and starting Locust against $Host ..."

# Activate virtual environment
$venvActivate = ".\venv\Scripts\activate.ps1"
if (Test-Path $venvActivate) {
    & $venvActivate
} else {
    Write-Host "Could not find venv at $venvActivate. Make sure you've created it."
    exit 1
}

# Start Locust with our locustfile
locust -f src/load_test/locustfile.py --host=$Host
