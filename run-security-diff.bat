@echo off
REM ========================================
REM Security Diff Analyzer - Windows Launcher
REM Automated security analysis for Centrifuge Protocol V3
REM ========================================

setlocal enabledelayedexpansion

echo.
echo ========================================
echo   Security Diff Analyzer
echo   Centrifuge Protocol V3
echo ========================================
echo.

REM Color support check
set "GREEN=[92m"
set "YELLOW=[93m"
set "RED=[91m"
set "BLUE=[94m"
set "NC=[0m"

REM Configuration
set "REPO_PATH=C:\Users\Erik\Desktop\Центрофугата\protocol-v3-3"
set "OUTPUT_DIR=security_reports"
set "TIMESTAMP=%date:~-4%%date:~3,2%%date:~0,2%_%time:~0,2%%time:~3,2%"
set "TIMESTAMP=%TIMESTAMP: =0%"

REM Check if repository exists
if not exist "%REPO_PATH%" (
    echo %RED%Error: Repository not found at %REPO_PATH%%NC%
    echo Please update REPO_PATH in this script
    pause
    exit /b 1
)

REM Create output directory
if not exist "%OUTPUT_DIR%" mkdir "%OUTPUT_DIR%"

REM Check for Python
python --version >nul 2>&1
if errorlevel 1 (
    echo %RED%Python not found!%NC%
    echo.
    echo Please install Python 3.7+ from python.org
    echo Then run this script again.
    echo.
    pause
    exit /b 1
)

echo %GREEN%[OK] Python found%NC%
echo.

REM Menu
echo Select analysis option:
echo.
echo 1. Quick Analysis (last 50 commits)
echo 2. Monthly Analysis (last 30 days)
echo 3. Full Analysis (last 4 months)
echo 4. Custom date range
echo 5. Compare with specific commit
echo.
set /p choice="Enter your choice (1-5): "

REM Set parameters based on choice
set "OLD_REF=HEAD~50"
set "NEW_REF=HEAD"
set "REPORT_NAME=quick"

if "%choice%"=="1" (
    set "OLD_REF=HEAD~50"
    set "REPORT_NAME=quick"
    echo.
    echo %BLUE%Running quick analysis ^(last 50 commits^)...%NC%
)

if "%choice%"=="2" (
    set "OLD_REF=HEAD@{1.month.ago}"
    set "REPORT_NAME=monthly"
    echo.
    echo %BLUE%Running monthly analysis...%NC%
)

if "%choice%"=="3" (
    set "OLD_REF=HEAD~300"
    set "REPORT_NAME=full"
    echo.
    echo %BLUE%Running full analysis ^(~4 months^)...%NC%
)

if "%choice%"=="4" (
    echo.
    set /p start_date="Enter start date (YYYY-MM-DD): "
    set "OLD_REF=HEAD@{!start_date!}"
    set "REPORT_NAME=custom"
    echo.
    echo %BLUE%Running custom analysis from !start_date!...%NC%
)

if "%choice%"=="5" (
    echo.
    set /p commit_hash="Enter commit hash to compare from: "
    set "OLD_REF=!commit_hash!"
    set "REPORT_NAME=compare"
    echo.
    echo %BLUE%Comparing from commit !commit_hash!...%NC%
)

REM Output file
set "OUTPUT_FILE=%OUTPUT_DIR%\security_diff_%REPORT_NAME%_%TIMESTAMP%.json"
set "SUMMARY_FILE=%OUTPUT_DIR%\summary_%REPORT_NAME%_%TIMESTAMP%.txt"

echo.
echo %YELLOW%Configuration:%NC%
echo   Repository: %REPO_PATH%
echo   Old ref: %OLD_REF%
echo   New ref: %NEW_REF%
echo   Output: %OUTPUT_FILE%
echo.

REM Run the analyzer
echo %GREEN%Starting analysis...%NC%
echo.

python security_diff_analyzer.py --repo "%REPO_PATH%" --old-ref "%OLD_REF%" --new-ref "%NEW_REF%" --output "%OUTPUT_FILE%" > "%SUMMARY_FILE%" 2>&1

if errorlevel 1 (
    echo.
    echo %RED%Analysis failed! Check %SUMMARY_FILE% for details%NC%
    type "%SUMMARY_FILE%"
    pause
    exit /b 1
)

echo.
echo %GREEN%========================================%NC%
echo %GREEN%  Analysis Complete!%NC%
echo %GREEN%========================================%NC%
echo.
echo %YELLOW%Reports generated:%NC%
echo   JSON Report: %OUTPUT_FILE%
echo   Summary: %SUMMARY_FILE%
echo.

REM Display summary
echo %BLUE%Displaying summary...%NC%
echo.
type "%SUMMARY_FILE%"

echo.
echo.
echo %YELLOW%Next steps:%NC%
echo   1. Review the JSON report: %OUTPUT_FILE%
echo   2. Check the summary above
echo   3. Update threat model with findings
echo   4. Run threat analyzer CLI with updated model
echo.

REM Ask if user wants to open reports
set /p open_report="Open JSON report in notepad? (y/n): "
if /i "%open_report%"=="y" (
    notepad "%OUTPUT_FILE%"
)

echo.
echo %GREEN%Done!%NC%
echo.
pause
