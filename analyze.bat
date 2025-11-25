@echo off
REM Centrifuge Threat Analyzer CLI Launcher for Windows
REM Version 1.0

echo.
echo ======================================================================
echo  Starting Centrifuge Threat Analyzer CLI...
echo ======================================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo.
    echo Please install Python 3.7 or later from python.org
    echo.
    pause
    exit /b 1
)

REM Run the CLI application
python threat_analyzer_cli.py

if errorlevel 1 (
    echo.
    echo Application exited with errors
    pause
)
