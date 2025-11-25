# 🛡️ Centrifuge Protocol V3 - Threat Modeling & Security Analysis Tool

[![Python 3.7+](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

> **Comprehensive threat modeling and automated security diff analysis toolkit for Centrifuge Protocol V3 smart contracts.**

## 🌟 Features

### 🔍 Security Diff Analyzer (NEW!)
- **Automated Git Analysis** - Analyzes commit history for security-relevant changes
- **Pattern Recognition** - Detects 10+ security pattern categories
- **Critical Change Detection** - Identifies removed checks, new external calls, access control changes
- **Comprehensive Reports** - JSON + human-readable output
- **One-Click Execution** - Windows `.bat` and Unix `.sh` launchers

### 📊 Threat Model Analysis
- **748 Identified Threats** - Complete threat model for Centrifuge V3
- **9 Priority Vulnerability Types** - Focused on critical security issues
- **Interactive HTML Viewer** - Filter, search, and export threats
- **Scope-Based Filtering** - Automatically exclude out-of-scope items
- **Multiple Analysis Tools** - CLI, advanced analyzer, universal analyzer

### 🎯 Bug Bounty Focused
- **Priority-Based Testing** - Know exactly where to focus
- **Commit-Level Tracking** - Link threats to specific code changes
- **Hotspot Identification** - Find frequently changed high-risk files
- **Historical Analysis** - Compare versions over time

## 📦 Installation

### Prerequisites
- Python 3.7 or higher
- Git
- Access to Centrifuge Protocol V3 repository

### Quick Setup

1. **Clone this repository:**
```bash
git clone https://github.com/erike123/Threat-Modeling.git
cd Threat-Modeling
```

2. **Verify Python installation:**
```bash
python --version
# or
python3 --version
```

3. **Configure repository path:**

Edit the launcher script for your OS:

**Windows (`run-security-diff.bat`):**
```batch
set "REPO_PATH=C:\path\to\protocol-v3"
```

**Linux/Mac (`run-security-diff.sh`):**
```bash
REPO_PATH="/path/to/protocol-v3"
```

## 🚀 Quick Start

### Option 1: Security Diff Analyzer (Recommended First Step)

**Windows:**
```batch
run-security-diff.bat
```

**Linux/Mac:**
```bash
chmod +x run-security-diff.sh
./run-security-diff.sh
```

**Choose analysis type:**
```
1. Quick Analysis (last 50 commits)
2. Monthly Analysis (last 30 days)
3. Full Analysis (last 4 months)     ← Recommended!
4. Custom date range
5. Compare with specific commit
```

### Option 2: Interactive Threat Model Viewer

1. Open `viewer-filtered.html` in your browser
2. Use filter chips for 9 priority vulnerability types
3. Search and export filtered results

### Option 3: Command-Line Analysis

```bash
# Run threat analyzer
python threat_analyzer_cli.py --analyze-all

# Filter by severity
python filter_threats.py

# Advanced analysis
python advanced_threat_analyzer.py
```

## 📂 Project Structure

```
Threat-Modeling/
├── Security Diff Analyzer (NEW!)
│   ├── security_diff_analyzer.py      # Main Python module
│   ├── run-security-diff.bat          # Windows launcher
│   ├── run-security-diff.sh           # Unix launcher
│   ├── SECURITY_DIFF_MODULE.md        # Complete documentation
│   └── SECURITY_DIFF_README.md        # Quick start guide
│
├── Threat Model Data
│   ├── threat-model.json              # 748 threats
│   ├── viewer-filtered.html           # Interactive viewer
│   ├── viewer.html                    # Original viewer
│   └── scope-config.json              # Scope configuration
│
├── Analysis Tools
│   ├── threat_analyzer_cli.py         # CLI analyzer
│   ├── advanced_threat_analyzer.py    # Advanced analysis
│   ├── universal_threat_analyzer.py   # Universal analyzer
│   ├── contract_analyzer.py           # Contract-specific
│   └── filter_threats.py              # Threat filtering
│
├── Launchers
│   ├── analyze.bat / analyze.sh       # Quick analyze
│   ├── analyze-universal.bat/.sh      # Universal analyze
│   └── run-comparison.bat/.sh         # Version comparison
│
├── Documentation
│   ├── README.md                      # Main README (this file)
│   ├── SETUP_COMPLETE.md              # Setup guide
│   ├── CLI_GUIDE.md                   # CLI usage
│   ├── QUICK_START.md                 # Quick start
│   ├── START_HERE.md                  # Getting started
│   └── UNIVERSAL_GUIDE.md             # Universal tool guide
│
└── Reports
    ├── security_reports/              # Security diff reports
    └── diagrams/                      # Generated diagrams
```

## 🎯 Use Cases

### 1. Bug Bounty Hunting

**Workflow:**
```bash
# Step 1: Analyze recent changes
./run-security-diff.sh
# Choose: 3 (Full Analysis)

# Step 2: Review HIGH severity findings
cat security_reports/summary_*.txt

# Step 3: Update focus areas
# Open viewer-filtered.html

# Step 4: Start testing
forge test --match-test testBatchCallback
```

### 2. Security Audit

**Before Audit:**
```bash
# Generate comprehensive report
python security_diff_analyzer.py \
    --repo /path/to/protocol-v3 \
    --commits-since "2025-06-01" \
    --output pre_audit.json
```

**Review Areas:**
- Removed security checks
- New external calls
- Access control changes
- Arithmetic modifications

### 3. Continuous Monitoring

**Weekly Monitoring:**
```bash
# Automated weekly check
python security_diff_analyzer.py \
    --repo /path/to/protocol-v3 \
    --commits-since "7 days ago" \
    --output weekly_$(date +%Y%m%d).json
```

### 4. Version Comparison

**Compare Releases:**
```bash
# Compare v3.0.0 to v3.1.0
python security_diff_analyzer.py \
    --repo /path/to/protocol-v3 \
    --old-ref v3.0.0 \
    --new-ref v3.1.0 \
    --output version_comparison.json
```

## 📊 Output Examples

### Security Diff Report

```json
{
  "metadata": {
    "commits_analyzed": 299,
    "security_commits": 57,
    "files_changed": 150
  },
  "security_critical": {
    "removed_checks": [
      {
        "file": "src/core/hub/ShareClassManager.sol",
        "line": "- require(amount > 0, \"Invalid amount\");",
        "severity": "HIGH"
      }
    ],
    "new_external_calls": [
      {
        "file": "src/vaults/BatchRequestManager.sol",
        "line": "+ (bool success,) = msg.sender.call{value: amount}(data);"
      }
    ]
  }
}
```

### Console Output

```
========================================
SECURITY DIFF ANALYSIS REPORT
========================================

Commits Analyzed: 299
Security-Related: 57
Files Changed: 150

SECURITY CRITICAL FINDINGS
---------------------------

🔴 Removed Checks (HIGH SEVERITY): 2
  File: ShareClassManager.sol
  Line: - require(amount > 0, "Invalid");

⚠️ New External Calls: 3
  File: BatchRequestManager.sol
  Line: + msg.sender.call{value: amount}(data);

🟡 Access Control Changes: 5
  File: NAVManager.sol
  Old: function updatePrice() internal auth
  New: function updatePrice() external
```

## 🔍 Detection Capabilities

### Security Patterns Detected

1. **Authentication & Access Control**
   - Auth modifier changes
   - Permission modifications
   - Role updates

2. **Arithmetic Operations**
   - Unchecked blocks
   - Overflow/underflow patterns
   - Integer operations

3. **Reentrancy**
   - NonReentrant modifiers
   - External calls
   - State changes after calls

4. **Input Validation**
   - Require statements
   - Assert statements
   - Revert conditions

5. **Cryptography**
   - Signature verification
   - Hash operations
   - ecrecover usage

6. **Money Flow**
   - Transfer operations
   - Mint/burn functions
   - Deposit/withdraw logic

7. **Upgrade Patterns**
   - Proxy modifications
   - Implementation changes
   - Initialization logic

8. **Oracle/Pricing**
   - Price updates
   - Oracle calls
   - Valuation changes

9. **Batch Operations**
   - Multicall patterns
   - Batch processing
   - Loop operations

10. **Cross-Chain**
    - Adapter modifications
    - Message passing
    - Bridge operations

## 🎓 Documentation

### Getting Started
- **[SETUP_COMPLETE.md](SETUP_COMPLETE.md)** - Complete setup instructions
- **[SECURITY_DIFF_README.md](SECURITY_DIFF_README.md)** - Quick start for security diff
- **[QUICK_START.md](QUICK_START.md)** - General quick start guide

### User Guides
- **[CLI_GUIDE.md](CLI_GUIDE.md)** - Command-line interface guide
- **[UNIVERSAL_GUIDE.md](UNIVERSAL_GUIDE.md)** - Universal analyzer guide
- **[SECURITY_DIFF_MODULE.md](SECURITY_DIFF_MODULE.md)** - Complete security diff docs

### Reference
- **[README.md](README.md)** - Original threat model README
- **[scope-config.json](scope-config.json)** - Scope definitions
- **[THREAT_MODEL.md](THREAT_MODEL.md)** - Threat model documentation

## 🛠️ Advanced Usage

### Custom Pattern Detection

Edit `security_diff_analyzer.py`:

```python
SECURITY_PATTERNS = {
    'my_custom_pattern': [
        r'customFunction',
        r'specialModifier'
    ]
}
```

### Programmatic Access

```python
from security_diff_analyzer import SecurityDiffAnalyzer

# Initialize
analyzer = SecurityDiffAnalyzer(
    repo_path="/path/to/repo",
    old_ref="HEAD~100",
    new_ref="HEAD"
)

# Generate report
report = analyzer.generate_report()

# Access findings
for check in report['security_critical']['removed_checks']:
    if check['severity'] == 'HIGH':
        print(f"Critical: {check['file']} - {check['line']}")
```

### CI/CD Integration

**GitHub Actions Example:**

```yaml
name: Security Diff Analysis
on: [push, pull_request]

jobs:
  security-diff:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
        with:
          fetch-depth: 0

      - name: Run Security Diff
        run: |
          python3 security_diff_analyzer.py \
            --repo . \
            --old-ref ${{ github.event.before }} \
            --new-ref ${{ github.sha }} \
            --output security_diff.json

      - name: Upload Report
        uses: actions/upload-artifact@v2
        with:
          name: security-diff-report
          path: security_diff.json
```

## 📈 Statistics

### Centrifuge Protocol V3 Analysis (Last 4 Months)

- **Commits Analyzed:** 299
- **Security-Related:** 57 commits
- **Fix Commits:** 42 commits
- **Files Changed:** 150+ Solidity files
- **Contributors:** 14 developers
- **Critical Fixes:** 3 HIGH severity
- **New Features:** 5 major additions
- **Architectural Changes:** 3 significant

### Threat Model Coverage

- **Total Threats:** 748
- **In-Scope:** 240+
- **Priority Categories:** 9
- **High/Critical Severity:** 156
- **Contracts Analyzed:** 172
- **Test Coverage:** 184 test files

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

### Development Setup

```bash
# Clone your fork
git clone https://github.com/YOUR_USERNAME/Threat-Modeling.git
cd Threat-Modeling

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install development dependencies (if any)
pip install -r requirements.txt  # If added later

# Run tests
python -m pytest tests/  # If tests added
```

## 📝 Changelog

### Version 1.0 (November 2025)
- ✅ Security Diff Analyzer module
- ✅ Automated git analysis
- ✅ Pattern-based detection
- ✅ Critical change identification
- ✅ Windows/Unix launchers
- ✅ Comprehensive documentation
- ✅ Integration with threat model

### Existing Features
- ✅ 748-threat comprehensive model
- ✅ Interactive HTML viewer
- ✅ Multiple CLI analyzers
- ✅ Scope-based filtering
- ✅ Export functionality

## 🔒 Security

This tool is designed for security analysis. If you discover any security vulnerabilities in the tool itself, please:

1. **DO NOT** open a public issue
2. Email: [your-email@example.com]
3. Include detailed description and reproduction steps

## 📜 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Centrifuge Team** - For the Protocol V3 codebase
- **Security Researchers** - For threat identification
- **Audit Firms** - Code4rena, SRLabs, Cantina, Spearbit, and others

## 📞 Support

### Documentation
- **Quick Start:** [SECURITY_DIFF_README.md](SECURITY_DIFF_README.md)
- **Complete Guide:** [SECURITY_DIFF_MODULE.md](SECURITY_DIFF_MODULE.md)
- **Setup Help:** [SETUP_COMPLETE.md](SETUP_COMPLETE.md)

### Resources
- **Centrifuge Docs:** https://docs.centrifuge.io/
- **Protocol Repo:** https://github.com/centrifuge/protocol-v3
- **Issues:** https://github.com/erike123/Threat-Modeling/issues

## 🎯 Roadmap

- [ ] Web interface for security diff analysis
- [ ] Database storage for historical analysis
- [ ] Automated threat model updates
- [ ] Integration with Slither/Mythril
- [ ] Real-time monitoring dashboard
- [ ] API for programmatic access
- [ ] Machine learning pattern detection
- [ ] Multi-repository support

## ⭐ Star History

If you find this tool useful, please consider giving it a star! ⭐

---

**Built with ❤️ for the Ethereum security community**

**Version:** 1.0
**Last Updated:** November 25, 2025
**Maintained by:** [@erike123](https://github.com/erike123)
