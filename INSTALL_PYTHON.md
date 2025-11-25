# Installing Python to Run the Analysis

## Quick Installation

### Option 1: Official Python (Recommended)
1. Go to https://www.python.org/downloads/
2. Download Python 3.11 or later for Windows
3. Run the installer
4. ✅ **IMPORTANT**: Check "Add Python to PATH" during installation
5. Click "Install Now"

### Option 2: Microsoft Store
1. Open Microsoft Store
2. Search for "Python 3.11" or later
3. Click "Get" to install

## Verify Installation

Open a new terminal and run:
```bash
python --version
```

You should see: `Python 3.11.x` or later

## Run the Analysis

Once Python is installed:

```bash
cd Desktop\centrifuge-threat-model
python run_v2_analysis.py
```

This will:
1. Scan all 135 Solidity contracts in Centrifuge V3
2. Detect vulnerabilities automatically
3. Generate threat-model-v2.json
4. Create a detailed comparison report
5. Show side-by-side statistics

**Expected Runtime**: 2-5 minutes

## Files Generated

After running the analysis:
- `threat-model-v2.json` - New threat model from source code
- `COMPARISON_REPORT.md` - Detailed comparison analysis
- `comparison-stats.json` - Statistics in JSON format

## Troubleshooting

**Issue**: "Python was not found"
- Solution: Reinstall Python and check "Add to PATH"
- Or use full path: `C:\Users\Erik\AppData\Local\Programs\Python\Python311\python.exe`

**Issue**: "ModuleNotFoundError"
- Solution: The scripts use only Python standard library, no pip installs needed

**Issue**: Script runs but finds 0 contracts
- Solution: Check the source path in run_v2_analysis.py line 42
