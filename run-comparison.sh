#!/bin/bash
# Centrifuge V3 Comparison Runner
# Automatically runs v2.0 analysis and compares with v1.0

echo ""
echo "======================================================================"
echo " CENTRIFUGE V3 THREAT ANALYSIS COMPARISON"
echo " v1.0 (Manual) vs v2.0 (Universal Analyzer)"
echo "======================================================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo ""
    echo "========================================"
    echo " ERROR: Python is not installed"
    echo "========================================"
    echo ""
    echo "Python is required to run the analysis."
    echo ""
    echo "Please follow these steps:"
    echo "  1. Open INSTALL_PYTHON.md"
    echo "  2. Follow the installation instructions"
    echo "  3. Run this script again"
    echo ""
    echo "Quick Install (Ubuntu/Debian):"
    echo "  sudo apt-get update"
    echo "  sudo apt-get install python3"
    echo ""
    echo "Quick Install (macOS):"
    echo "  brew install python3"
    echo ""
    read -p "Press Enter to exit..."
    exit 1
fi

echo "✓ Python found!"
python3 --version
echo ""

# Check if source directory exists
if [ ! -d "C:\Users\Erik\Desktop\Центрофугата\protocol-v3-3\src" ]; then
    echo ""
    echo "========================================"
    echo " ERROR: Source code not found"
    echo "========================================"
    echo ""
    echo "Expected location: C:\Users\Erik\Desktop\Центрофугата\protocol-v3-3\src"
    echo ""
    echo "Please verify the Centrifuge V3 source code is in the correct location."
    echo ""
    read -p "Press Enter to exit..."
    exit 1
fi

echo "✓ Source code found!"
echo "  Location: C:\Users\Erik\Desktop\Центрофугата\protocol-v3-3\src"
echo ""

# Check if v1.0 threat model exists
if [ ! -f "threat-model.json" ]; then
    echo ""
    echo "========================================"
    echo " ERROR: v1.0 threat model not found"
    echo "========================================"
    echo ""
    echo "Expected file: threat-model.json"
    echo ""
    echo "Please ensure you are running this script from the centrifuge-threat-model directory."
    echo ""
    read -p "Press Enter to exit..."
    exit 1
fi

echo "✓ v1.0 threat model found!"
echo "  File: threat-model.json"
echo ""

echo "======================================================================"
echo " Starting Analysis..."
echo "======================================================================"
echo ""
echo "This will:"
echo "  1. Scan 135 Solidity contracts in Centrifuge V3"
echo "  2. Detect vulnerabilities automatically"
echo "  3. Generate threat-model-v2.json"
echo "  4. Compare with v1.0 threat model"
echo "  5. Create detailed comparison report"
echo ""
echo "Expected time: 2-5 minutes"
echo ""
read -p "Press Enter to continue..."

# Make script executable
chmod +x "$0" 2>/dev/null

# Run the analysis
python3 run_v2_analysis.py

if [ $? -ne 0 ]; then
    echo ""
    echo "========================================"
    echo " Analysis completed with errors"
    echo "========================================"
    echo ""
    echo "Please review the error messages above."
    echo ""
    read -p "Press Enter to exit..."
    exit 1
fi

echo ""
echo "======================================================================"
echo " ✅ ANALYSIS COMPLETE!"
echo "======================================================================"
echo ""
echo "Generated files:"
echo "  1. threat-model-v2.json       - New threat model from source code"
echo "  2. COMPARISON_REPORT.md        - Detailed comparison analysis"
echo "  3. comparison-stats.json       - Statistics in JSON format"
echo ""
echo "Next steps:"
echo "  1. Open COMPARISON_REPORT.md to review findings"
echo "  2. Compare with original threat-model.json"
echo "  3. View results in report_generator.html"
echo ""
read -p "Would you like to open the comparison report now? (y/n) " open_report

if [ "$open_report" = "y" ] || [ "$open_report" = "Y" ]; then
    if command -v xdg-open &> /dev/null; then
        xdg-open COMPARISON_REPORT.md &
    elif command -v open &> /dev/null; then
        open COMPARISON_REPORT.md &
    else
        echo "Please open COMPARISON_REPORT.md manually"
    fi
    echo ""
    echo "Opening comparison report..."
fi

echo ""
echo "======================================================================"
echo " Thank you for using the Centrifuge V3 Threat Analyzer!"
echo "======================================================================"
echo ""
