#!/bin/bash
# ========================================
# Security Diff Analyzer - Unix Launcher
# Automated security analysis for Centrifuge Protocol V3
# ========================================

set -e

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

echo ""
echo "========================================"
echo "  Security Diff Analyzer"
echo "  Centrifuge Protocol V3"
echo "========================================"
echo ""

# Configuration
REPO_PATH="../Центрофугата/protocol-v3-3"
OUTPUT_DIR="security_reports"
TIMESTAMP=$(date +"%Y%m%d_%H%M%S")

# Check if repository exists
if [ ! -d "$REPO_PATH" ]; then
    echo -e "${RED}Error: Repository not found at $REPO_PATH${NC}"
    echo "Please update REPO_PATH in this script"
    exit 1
fi

# Create output directory
mkdir -p "$OUTPUT_DIR"

# Check for Python
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}Python3 not found!${NC}"
    echo ""
    echo "Please install Python 3.7+ and try again"
    exit 1
fi

echo -e "${GREEN}[OK] Python found${NC}"
echo ""

# Menu
echo "Select analysis option:"
echo ""
echo "1. Quick Analysis (last 50 commits)"
echo "2. Monthly Analysis (last 30 days)"
echo "3. Full Analysis (last 4 months)"
echo "4. Custom date range"
echo "5. Compare with specific commit"
echo ""
read -p "Enter your choice (1-5): " choice

# Set parameters based on choice
OLD_REF="HEAD~50"
NEW_REF="HEAD"
REPORT_NAME="quick"

case $choice in
    1)
        OLD_REF="HEAD~50"
        REPORT_NAME="quick"
        echo ""
        echo -e "${BLUE}Running quick analysis (last 50 commits)...${NC}"
        ;;
    2)
        OLD_REF="HEAD@{1.month.ago}"
        REPORT_NAME="monthly"
        echo ""
        echo -e "${BLUE}Running monthly analysis...${NC}"
        ;;
    3)
        OLD_REF="HEAD~300"
        REPORT_NAME="full"
        echo ""
        echo -e "${BLUE}Running full analysis (~4 months)...${NC}"
        ;;
    4)
        echo ""
        read -p "Enter start date (YYYY-MM-DD): " start_date
        OLD_REF="HEAD@{$start_date}"
        REPORT_NAME="custom"
        echo ""
        echo -e "${BLUE}Running custom analysis from $start_date...${NC}"
        ;;
    5)
        echo ""
        read -p "Enter commit hash to compare from: " commit_hash
        OLD_REF="$commit_hash"
        REPORT_NAME="compare"
        echo ""
        echo -e "${BLUE}Comparing from commit $commit_hash...${NC}"
        ;;
    *)
        echo -e "${RED}Invalid choice${NC}"
        exit 1
        ;;
esac

# Output files
OUTPUT_FILE="$OUTPUT_DIR/security_diff_${REPORT_NAME}_${TIMESTAMP}.json"
SUMMARY_FILE="$OUTPUT_DIR/summary_${REPORT_NAME}_${TIMESTAMP}.txt"

echo ""
echo -e "${YELLOW}Configuration:${NC}"
echo "  Repository: $REPO_PATH"
echo "  Old ref: $OLD_REF"
echo "  New ref: $NEW_REF"
echo "  Output: $OUTPUT_FILE"
echo ""

# Run the analyzer
echo -e "${GREEN}Starting analysis...${NC}"
echo ""

python3 security_diff_analyzer.py \
    --repo "$REPO_PATH" \
    --old-ref "$OLD_REF" \
    --new-ref "$NEW_REF" \
    --output "$OUTPUT_FILE" \
    | tee "$SUMMARY_FILE"

if [ ${PIPESTATUS[0]} -ne 0 ]; then
    echo ""
    echo -e "${RED}Analysis failed! Check $SUMMARY_FILE for details${NC}"
    exit 1
fi

echo ""
echo -e "${GREEN}========================================${NC}"
echo -e "${GREEN}  Analysis Complete!${NC}"
echo -e "${GREEN}========================================${NC}"
echo ""
echo -e "${YELLOW}Reports generated:${NC}"
echo "  JSON Report: $OUTPUT_FILE"
echo "  Summary: $SUMMARY_FILE"
echo ""

echo -e "${YELLOW}Next steps:${NC}"
echo "  1. Review the JSON report: $OUTPUT_FILE"
echo "  2. Check the summary above"
echo "  3. Update threat model with findings"
echo "  4. Run threat analyzer CLI with updated model"
echo ""

# Ask if user wants to view report
read -p "View JSON report? (y/n): " view_report
if [[ "$view_report" =~ ^[Yy]$ ]]; then
    if command -v less &> /dev/null; then
        less "$OUTPUT_FILE"
    elif command -v more &> /dev/null; then
        more "$OUTPUT_FILE"
    else
        cat "$OUTPUT_FILE"
    fi
fi

echo ""
echo -e "${GREEN}Done!${NC}"
echo ""
