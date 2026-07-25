$ErrorActionPreference = "Stop"

$root = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $root

$tmpPath = Join-Path $root ".tmp"
if (-not (Test-Path $tmpPath)) {
    New-Item -ItemType Directory -Path $tmpPath | Out-Null
}

$env:TEMP = $tmpPath
$env:TMP = $tmpPath

if (Test-Path ".\.conda\python.exe") {
    & ".\.conda\python.exe" "app\main.py"
    exit $LASTEXITCODE
}

if (Test-Path ".\.venv\Scripts\python.exe") {
    & ".\.venv\Scripts\python.exe" "app\main.py"
    exit $LASTEXITCODE
}

throw "Python environment not found. Create .conda with Python 3.11 and install requirements."
