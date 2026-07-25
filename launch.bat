@echo off
setlocal
cd /d "%~dp0"

if not exist ".tmp" mkdir ".tmp"
set "TEMP=%cd%\.tmp"
set "TMP=%TEMP%"

if exist ".conda\python.exe" (
    ".conda\python.exe" "app\main.py"
) else if exist ".venv\Scripts\python.exe" (
    ".venv\Scripts\python.exe" "app\main.py"
) else (
    python "app\main.py"
)

if errorlevel 1 (
    echo.
    echo Application failed to start.
    echo Install dependencies with one of:
    echo   conda create -p .conda python=3.11 -y
    echo   .\.conda\python.exe -m pip install -r requirements.txt
    pause
)

endlocal
