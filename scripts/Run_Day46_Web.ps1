$ErrorActionPreference = 'Stop'
$root = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path
Set-Location $root
$py = Join-Path $root '.venv\Scripts\python.exe'
if (-not (Test-Path -LiteralPath $py)) {
    # Use the default registered Python. Kaggle checkpoint requires sklearn==1.6.1.
    & python -m venv '.venv'
    if ($LASTEXITCODE -ne 0) { throw 'Python virtual environment creation failed' }
    & $py -m pip install -r 'backend\requirements.txt'
    if ($LASTEXITCODE -ne 0) { throw 'Dependency installation failed' }
}
& $py -m pytest -q tests
if ($LASTEXITCODE -ne 0) { throw 'Unit tests failed' }
& $py -c "import sys; sys.path.insert(0, 'backend'); from app import get_models; m=get_models(); print('[CHECKPOINT SHA256 PASS]', list(m))"
if ($LASTEXITCODE -ne 0) { throw 'Models could not be loaded / SHA256 mismatch' }
Write-Host 'Open http://127.0.0.1:8000' -ForegroundColor Green
& $py -m uvicorn app:app --app-dir backend --host 127.0.0.1 --port 8000
