@echo off
REM Centrifuge V3 Comparison Runner
REM Automatically runs v2.0 analysis and compares with v1.0

echo.
echo ======================================================================
echo  CENTRIFUGE V3 THREAT ANALYSIS COMPARISON
echo  v1.0 (Manual) vs v2.0 (Universal Analyzer)
echo ======================================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo.
    echo ========================================
    echo  ERROR: Python is not installed
    echo ========================================
    echo.
    echo Python is required to run the analysis.
    echo.
    echo Please follow these steps:
    echo   1. Open INSTALL_PYTHON.md
    echo   2. Follow the installation instructions
    echo   3. Run this script again
    echo.
    echo Quick Install:
    echo   1. Go to https://python.org/downloads/
    echo   2. Download Python 3.11+
    echo   3. Check "Add Python to PATH"
    echo   4. Install
    echo.
    pause
    exit /b 1
)

echo ✓ Python found!
python --version
echo.

REM Check if source directory exists
if not exist "C:\Users\Erik\Desktop\Центрофугата\protocol-v3-3\src" (
    echo.
    echo ========================================
    echo  ERROR: Source code not found
    echo ========================================
    echo.
    echo Expected location: C:\Users\Erik\Desktop\Центрофугата\protocol-v3-3\src
    echo.
    echo Please verify the Centrifuge V3 source code is in the correct location.
    echo.
    pause
    exit /b 1
)

echo ✓ Source code found!
echo   Location: C:\Users\Erik\Desktop\Центрофугата\protocol-v3-3\src
echo.

REM Check if v1.0 threat model exists
if not exist "threat-model.json" (
    echo.
    echo ========================================
    echo  ERROR: v1.0 threat model not found
    echo ========================================
    echo.
    echo Expected file: threat-model.json
    echo.
    echo Please ensure you are running this script from the centrifuge-threat-model directory.
    echo.
    pause
    exit /b 1
)

echo ✓ v1.0 threat model found!
echo   File: threat-model.json
echo.

echo ======================================================================
echo  Starting Analysis...
echo ======================================================================
echo.
echo This will:
echo   1. Scan 135 Solidity contracts in Centrifuge V3
echo   2. Detect vulnerabilities automatically
echo   3. Generate threat-model-v2.json
echo   4. Compare with v1.0 threat model
echo   5. Create detailed comparison report
echo.
echo Expected time: 2-5 minutes
echo.
pause

REM Run the analysis
python run_v2_analysis.py

if errorlevel 1 (
    echo.
    echo ========================================
    echo  Analysis completed with errors
    echo ========================================
    echo.
    echo Please review the error messages above.
    echo.
    pause
    exit /b 1
)

echo.
echo ======================================================================
echo  ✅ ANALYSIS COMPLETE!
echo ======================================================================
echo.
echo Generated files:
echo   1. threat-model-v2.json       - New threat model from source code
echo   2. COMPARISON_REPORT.md        - Detailed comparison analysis
echo   3. comparison-stats.json       - Statistics in JSON format
echo.
echo Next steps:
echo   1. Open COMPARISON_REPORT.md to review findings
echo   2. Compare with original threat-model.json
echo   3. View results in report_generator.html
echo.
echo Would you like to open the comparison report now? (y/n)
set /p open_report=

if /i "%open_report%"=="y" (
    start COMPARISON_REPORT.md
    echo.
    echo Opening comparison report...
)

echo.
echo ======================================================================
echo  Thank you for using the Centrifuge V3 Threat Analyzer!
echo ======================================================================
echo.
pause
