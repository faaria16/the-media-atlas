@echo off
setlocal

cd /d "%~dp0"

echo ========================================
echo          THE MEDIA ATLAS
echo ========================================
echo.

if exist ".venv\Scripts\python.exe" (
    ".venv\Scripts\python.exe" "scripts\start_app.py"
) else (
    python "scripts\start_app.py"
)

if errorlevel 1 (
    echo.
    echo The launcher encountered an error.
    pause
)

endlocal
