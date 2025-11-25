#!/bin/bash
# Universal Web3 Threat Analyzer CLI Launcher
# Works with ANY Web3/DeFi/Smart Contract Project
# Version 2.0

echo ""
echo "======================================================================"
echo " Starting Universal Web3 Threat Analyzer CLI..."
echo "======================================================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed or not in PATH"
    echo ""
    echo "Please install Python 3.7 or later"
    echo ""
    exit 1
fi

# Make script executable
chmod +x "$0" 2>/dev/null

# Run the CLI application
python3 universal_threat_analyzer.py

if [ $? -ne 0 ]; then
    echo ""
    echo "Application exited with errors"
    read -p "Press Enter to exit..."
fi
