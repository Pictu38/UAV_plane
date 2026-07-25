$ErrorActionPreference = "Stop"

$root = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $root

$tmpPath = Join-Path $root ".tmp"
$pytestTemp = Join-Path $tmpPath "pytest"
if (-not (Test-Path $pytestTemp)) {
    New-Item -ItemType Directory -Force -Path $pytestTemp | Out-Null
}

$env:TEMP = $tmpPath
$env:TMP = $tmpPath

if (Test-Path ".\.conda\python.exe") {
    & ".\.conda\python.exe" -m pytest app\tests -q --basetemp="$pytestTemp"
    exit $LASTEXITCODE
}

if (Test-Path ".\.venv\Scripts\python.exe") {
    & ".\.venv\Scripts\python.exe" -m pytest app\tests -q --basetemp="$pytestTemp"
    exit $LASTEXITCODE
}

throw "Python environment not found. Create .conda with Python 3.11 and install requirements."
