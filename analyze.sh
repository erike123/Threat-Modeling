#!/bin/bash
# Centrifuge Threat Analyzer CLI Launcher for Unix/Linux/Mac
# Version 1.0

echo ""
echo "======================================================================"
echo " Starting Centrifuge Threat Analyzer CLI..."
echo "======================================================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed or not in PATH"
    echo ""
    echo "Please install Python 3.7 or later:"
    echo "  - Ubuntu/Debian: sudo apt-get install python3"
    echo "  - macOS: brew install python3"
    echo "  - Or download from python.org"
    echo ""
    exit 1
fi

# Make script executable if not already
chmod +x "$0" 2>/dev/null

# Run the CLI application
python3 threat_analyzer_cli.py

if [ $? -ne 0 ]; then
    echo ""
    echo "Application exited with errors"
    read -p "Press Enter to exit..."
fi
