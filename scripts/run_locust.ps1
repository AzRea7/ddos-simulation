param(
    [string]$TargetHost = "http://localhost:5000"
)

Write-Host "Activating venv and starting Locust against $TargetHost ..."

# Activate virtual environment
$venvActivate = ".\venv\Scripts\activate.ps1"
if (Test-Path $venvActivate) {
    & $venvActivate
} else {
    Write-Host "Could not find venv at $venvActivate. Make sure you've created it."
    exit 1
}

locust -f src/load_test/locustfile.py --host=$TargetHost
