@echo off
REM Universal Web3 Threat Analyzer CLI Launcher for Windows
REM Works with ANY Web3/DeFi/Smart Contract Project
REM Version 2.0

echo.
echo ======================================================================
echo  Starting Universal Web3 Threat Analyzer CLI...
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
python universal_threat_analyzer.py

if errorlevel 1 (
    echo.
    echo Application exited with errors
    pause
)
