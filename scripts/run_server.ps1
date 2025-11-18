# scripts/run_server.ps1

param(
    [int]$Port = 5000
)

Write-Host "Activating venv and starting Flask server on port $Port..."

# Activate virtual environment
$venvActivate = ".\venv\Scripts\activate.ps1"
if (Test-Path $venvActivate) {
    & $venvActivate
} else {
    Write-Host "Could not find venv at $venvActivate. Make sure you've created it."
    exit 1
}

# Run app as a module so relative imports work
python -m src.server.app
