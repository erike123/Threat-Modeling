# 🛡️ Centrifuge Threat Analyzer CLI - User Guide

## Standalone Command-Line Security Analysis Tool

**Version:** 1.0
**Platform:** Windows, macOS, Linux
**Requirements:** Python 3.7+

---

## 📦 Quick Start

### Windows

```cmd
cd Desktop\centrifuge-threat-model
analyze.bat
```

Or:

```cmd
python threat_analyzer_cli.py
```

### macOS / Linux

```bash
cd ~/Desktop/centrifuge-threat-model
./analyze.sh
```

Or:

```bash
python3 threat_analyzer_cli.py
```

---

## 🎯 Features

### Interactive Terminal Interface
- **Color-coded menus** for easy navigation
- **Step-by-step wizards** for complex tasks
- **Progress indicators** for long-running operations
- **Input validation** to prevent errors
- **Status display** showing current configuration

### Comprehensive Analysis
- ✅ 25+ attack vectors across 5 categories
- ✅ Risk categorization (Financial, Technical, Governance)
- ✅ MEV exploitation path mapping
- ✅ Oracle manipulation analysis
- ✅ Cross-chain security vectors
- ✅ Privilege escalation mapping
- ✅ Attack simulation scenarios
- ✅ Incident response runbooks

### Multiple Report Formats
- 📄 **HTML** - Interactive web reports
- 📝 **Markdown** - Text-based documentation
- 📊 **PDF** - Print HTML to PDF
- 📈 **Executive Summary** - CTO briefing
- 🎯 **Simulation Reports** - Attack scenarios

### Configuration Management
- Custom output directories
- Analysis depth control (Quick/Standard/Comprehensive)
- Toggle simulations and diagrams
- Persistent settings storage

---

## 📋 Menu Structure

```
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║          🛡️  CENTRIFUGE THREAT ANALYZER CLI  🛡️              ║
║                                                              ║
║         Smart Contract Security Analysis Tool                ║
║                    Version 1.0                               ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝

MAIN MENU
==============================================================

  1. 🔍 Load Threat Model
  2. ⚙️  Configure Settings
  3. 🚀 Run Analysis (Quick)
  4. 🛡️  Run Analysis (Comprehensive)
  5. 📊 Generate Report
  6. 🎯 Attack Simulation Wizard
  7. 📁 View Previous Reports
  8. 💡 Help & Documentation
  0. 🚪 Exit
```

---

## 🔍 Option 1: Load Threat Model

### What It Does
Loads your threat model JSON file for analysis.

### Steps
1. Select from detected files (if any found)
2. Or enter custom file path
3. File is validated and loaded
4. Shows contract and threat count

### Example
```
Found threat model files:

  1. threat-model.json (1.2 MB)
  2. centrifuge-threats.json (850 KB)

  0. Enter custom path
  Q. Back to main menu

Select file: 1

✓ Threat model loaded successfully!
  Contracts: 172
  Threats: 748
```

### Requirements
- File must be valid JSON
- Must contain 'contracts' array
- Each contract should have 'threats' array

---

## ⚙️ Option 2: Configure Settings

### What It Does
Customize analysis and report generation settings.

### Settings Available

#### 1. Output Directory
- **Default:** `reports`
- **Purpose:** Where all generated reports are saved
- **Example:** `security_reports`, `audit_2024`

#### 2. Analysis Depth
- **Quick:** Basic analysis (30 seconds)
  - Core attack vectors
  - Basic risk assessment
  - No simulations

- **Standard:** Recommended (1 minute)
  - Full attack vector analysis
  - Risk categorization
  - Limited simulations

- **Comprehensive:** Detailed (2+ minutes)
  - Complete analysis
  - Multiple attack simulations
  - Full incident response runbooks
  - CTO executive briefing

#### 3. Include Simulations
- **Toggle:** Yes/No
- **Purpose:** Generate realistic attack scenarios
- **Impact:** Adds ~30 seconds to analysis time

#### 4. Generate Diagrams
- **Toggle:** Yes/No
- **Purpose:** Create Mermaid attack flow diagrams
- **Impact:** Included in HTML reports

### Configuration File
Settings are saved to `analyzer_config.json`:

```json
{
  "threat_model_file": "threat-model.json",
  "output_dir": "reports",
  "analysis_depth": "comprehensive",
  "include_simulations": true,
  "generate_diagrams": true,
  "last_run": "2025-11-24T10:30:00"
}
```

---

## 🚀 Option 3: Run Analysis (Quick)

### What It Does
Performs fast threat analysis (~30 seconds).

### Includes
- ✅ Attack vector identification
- ✅ Risk categorization
- ✅ MEV path analysis
- ✅ Oracle vulnerability mapping
- ✅ Cross-chain vectors
- ✅ Privilege escalation paths

### Does NOT Include
- ❌ Detailed attack simulations
- ❌ Incident response runbooks
- ❌ Executive briefing

### Output
- `analysis_quick_YYYYMMDD_HHMMSS.json`

### When to Use
- Rapid security check
- CI/CD pipeline integration
- Pre-audit quick scan
- Development iteration testing

---

## 🛡️ Option 4: Run Analysis (Comprehensive)

### What It Does
Performs complete threat analysis (~2 minutes).

### Includes Everything from Quick, Plus:
- ✅ 5+ realistic attack simulation scenarios
- ✅ Step-by-step attack execution plans
- ✅ Complete incident response runbooks
- ✅ Detection methods for each vector
- ✅ CTO executive briefing
- ✅ Financial exposure estimates
- ✅ Resource requirement analysis

### Output
- `analysis_comprehensive_YYYYMMDD_HHMMSS.json`

### When to Use
- Pre-deployment security assessment
- External audit preparation
- Executive presentations
- Incident response planning
- Security documentation

### Progress Display
```
Loading threat model....... ✓
Analyzing attack vectors....... ✓
Categorizing risks....... ✓
Mapping MEV exploitation paths....... ✓
Analyzing oracle vulnerabilities....... ✓
Mapping cross-chain vectors....... ✓
Analyzing privilege escalation....... ✓
Generating attack simulations....... ✓
Creating incident response runbooks....... ✓
Building CTO briefing....... ✓

✓ Analysis Complete!

Report saved to: reports/analysis_comprehensive_20251124_103045.json

Summary:
  Contracts: 172
  Threats: 748
  Critical Vectors: 12
  High Risk: 18
  Overall Risk: HIGH
```

---

## 📊 Option 5: Generate Report

### What It Does
Creates various report formats from analysis data.

### Report Types

#### 1. HTML Report (Interactive)
- **Output:** `report_YYYYMMDD_HHMMSS.html`
- **Features:**
  - Interactive navigation
  - Collapsible sections
  - Attack flow diagrams (Mermaid)
  - Risk distribution charts (Chart.js)
  - Color-coded severity levels
  - Print-optimized CSS
- **Use:** Open in any web browser
- **Best For:** Presentations, sharing with team

#### 2. Markdown Report
- **Output:** `report_YYYYMMDD_HHMMSS.md`
- **Features:**
  - Plain text formatting
  - Tables for structured data
  - GitHub-compatible
  - Version control friendly
- **Best For:** Documentation, GitHub repos

#### 3. PDF Report
- **Process:**
  1. Generates HTML report
  2. Instructions to print to PDF
  3. Ctrl+P → Save as PDF
- **Output:** User-generated PDF (20-70 pages)
- **Best For:** External distribution, archival

#### 4. Executive Summary
- **Output:** `executive_summary_YYYYMMDD_HHMMSS.txt`
- **Contents:**
  - 2-3 page briefing
  - Overall risk assessment
  - Top 5 critical risks
  - Deployment recommendation
  - Financial exposure estimates
  - Timeline for remediation
  - Resource requirements
- **Best For:** CTO, CEO, Board presentations

#### 5. Attack Simulation Report
- **Output:** `simulations_YYYYMMDD_HHMMSS.txt`
- **Contents:**
  - Detailed attack scenarios
  - Step-by-step execution
  - Expected outcomes
  - Incident response procedures
- **Best For:** Security team training, runbooks

---

## 🎯 Option 6: Attack Simulation Wizard

### What It Does
Interactive viewer for attack simulation scenarios.

### Features
- Browse available simulations
- View detailed attack steps
- Review detection methods
- Access incident response runbooks

### Simulation Display

```
======================================================================
SIM-001: Price Manipulation via Oracle Staleness
======================================================================

SCENARIO:
  Attacker: Sophisticated MEV bot operator
  Resources: High - Requires MEV bot infrastructure, capital
  Timeline: Minutes to hours

ATTACK STEPS:
  1. Monitor oracle update frequency and identify staleness window
  2. Wait for market price divergence from on-chain oracle price
  3. Execute large deposit/withdrawal at stale price
  4. Wait for oracle update
  5. Execute reverse operation at updated price
  6. Extract profit from price difference

EXPECTED OUTCOME:
  Financial Impact: $100K - $10M+ depending on TVL
  Operational Impact: High - Direct fund loss
  Recovery Time: 24-72 hours with incident response

DETECTION METHODS:
  • Real-time monitoring of contract events
  • Anomaly detection on transaction patterns
  • Oracle price deviation alerts
  • MEV-boost monitoring

INCIDENT RESPONSE RUNBOOK:

1. IMMEDIATE ACTIONS
  ⚠️  ALERT: Confirm attack is occurring
  ⏸️  PAUSE: Activate Guardian pause if available
  📞 NOTIFY: Alert core team and security partners
  🔍 ASSESS: Determine scope and impact
  💰 ESTIMATE: Calculate potential or actual losses

2. CONTAINMENT
  🛑 Stop ongoing attack vector (pause, circuit breaker)
  🔒 Prevent new transactions to affected functions
  📊 Monitor for attack spread to other contracts
  💾 Preserve evidence (transactions, logs, state)

3. RECOVERY
  🔧 Deploy fix or workaround
  ✅ Test fix thoroughly in sandbox
  🚀 Execute emergency upgrade if needed
  💸 Coordinate with users on fund recovery
  📢 Public communication about incident
```

### Navigation
- Use number keys to select simulations
- Press '0' to return to main menu
- All runbooks included for easy reference

---

## 📁 Option 7: View Previous Reports

### What It Does
Lists all previously generated reports.

### Display
```
Previous Reports

Analysis Reports:

  1. analysis_comprehensive_20251124_103045.json - 2025-11-24 10:30 (156.3 KB)
  2. analysis_quick_20251124_092130.json - 2025-11-24 09:21 (98.7 KB)
  3. analysis_comprehensive_20251123_153020.json - 2025-11-23 15:30 (154.1 KB)

HTML Reports:

  1. report_20251124_103500.html - 2025-11-24 10:35
  2. report_20251123_154000.html - 2025-11-23 15:40
```

### Features
- Shows last 10 reports of each type
- Displays creation date and time
- Shows file sizes for JSON files
- Sorted by modification time (newest first)

---

## 💡 Option 8: Help & Documentation

### What It Does
Displays comprehensive help information.

### Sections
1. **Getting Started** - Quick start guide
2. **Features** - Complete feature list
3. **Configuration** - Settings explanation
4. **File Requirements** - What files are needed
5. **Output Files** - What gets generated
6. **Troubleshooting** - Common issues and solutions
7. **Support** - Where to find more help

---

## 🚪 Option 0: Exit

### What It Does
Safely exits the application.

### Features
- Saves current configuration
- Displays thank you message
- Clean terminal exit

---

## 📂 File Structure

```
centrifuge-threat-model/
│
├── threat_analyzer_cli.py          ⭐ Main CLI application
├── analyze.bat                      🪟 Windows launcher
├── analyze.sh                       🐧 Unix/Linux/Mac launcher
│
├── threat-model.json                📊 Input threat data
├── advanced_threat_analyzer.py      🔧 Analysis engine
├── report_generator.html            📄 HTML report template
│
├── analyzer_config.json             ⚙️  Configuration (auto-created)
│
├── reports/                         📁 Output directory
│   ├── analysis_*.json
│   ├── report_*.html
│   ├── report_*.md
│   ├── executive_summary_*.txt
│   └── simulations_*.txt
│
└── docs/
    ├── CLI_GUIDE.md                 📖 This file
    ├── ADVANCED_ANALYSIS_README.md  📚 Detailed documentation
    └── QUICK_START.md               🚀 Quick reference
```

---

## 🎨 Color Coding

The CLI uses colors for better readability:

- **🔵 BLUE** - Menus, separators
- **🟢 GREEN** - Success messages, valid inputs
- **🟡 YELLOW** - Warnings, information, progress
- **🔴 RED** - Errors, critical issues
- **🟣 CYAN** - File paths, configuration values
- **⚫ BOLD** - Headers, important text

---

## ⚙️ Configuration File

### Location
`analyzer_config.json` (created automatically)

### Structure
```json
{
  "threat_model_file": "threat-model.json",
  "output_dir": "reports",
  "analysis_depth": "comprehensive",
  "include_simulations": true,
  "generate_diagrams": true,
  "last_run": "2025-11-24T10:30:45.123456"
}
```

### Editing Manually
You can edit this file directly:
1. Close the CLI application
2. Edit `analyzer_config.json` in a text editor
3. Restart the CLI
4. Changes will be loaded automatically

---

## 🔧 Troubleshooting

### "Python not found"
**Problem:** Python not installed or not in PATH

**Solutions:**
- **Windows:** Download from python.org and install
- **macOS:** Install via Homebrew: `brew install python3`
- **Linux:** `sudo apt-get install python3`

After installing, verify:
```bash
python --version
# or
python3 --version
```

### "Threat model not loaded"
**Problem:** No threat model file selected

**Solution:**
1. Press '1' in main menu
2. Select `threat-model.json`
3. Or provide path to your threat model file

### "Analysis failed"
**Problem:** Missing dependency files

**Solution:**
Ensure these files exist in same directory:
- `threat-model.json`
- `advanced_threat_analyzer.py`
- `threat_analyzer_cli.py`

### "No reports found"
**Problem:** Haven't run analysis yet

**Solution:**
1. Load threat model (Option 1)
2. Run analysis (Option 3 or 4)
3. Then view/generate reports

### "Invalid JSON format"
**Problem:** Corrupt or invalid threat model file

**Solution:**
- Check file is valid JSON
- Ensure it has 'contracts' array
- Validate with JSON linter

### Terminal shows weird characters (Windows)
**Problem:** Windows terminal doesn't support ANSI colors

**Solution:**
- Use Windows Terminal (recommended)
- Or use PowerShell
- Or use Git Bash
- Command Prompt may show escape codes

---

## 📊 Output Files Explained

### Analysis JSON (`analysis_*.json`)
Complete analysis data in machine-readable format.

**Contents:**
- Metadata (timestamp, version)
- Executive summary
- Attack vectors with risk scores
- Categorization (Financial, Technical, Governance)
- Attack simulations
- MEV exploitation paths
- Oracle manipulation vectors
- Cross-chain security analysis
- Privilege escalation mapping
- Recommendations
- CTO briefing

**Size:** 150-200 KB (comprehensive)

### HTML Report (`report_*.html`)
Interactive web-based report.

**Features:**
- Navigation menu
- Collapsible sections
- Interactive diagrams (Mermaid)
- Charts (Chart.js)
- Print to PDF support
- Mobile responsive

**Best For:** Presentations, sharing

### Markdown Report (`report_*.md`)
Text-based documentation.

**Features:**
- Plain text with formatting
- Tables for data
- Lists for findings
- Code blocks for details
- GitHub compatible

**Best For:** Version control, documentation

### Executive Summary (`executive_summary_*.txt`)
CTO/CEO briefing document.

**Contents:**
- 2-3 page summary
- Risk assessment
- Top 5 risks
- Financial exposure
- Deployment recommendation
- Timeline
- Resource requirements
- Decision points

**Best For:** Leadership presentations

### Simulation Report (`simulations_*.txt`)
Attack scenario documentation.

**Contents:**
- 5+ detailed scenarios
- Step-by-step attacks
- Expected outcomes
- Detection methods
- Full incident response runbooks

**Best For:** Security team training

---

## 🚀 Best Practices

### 1. Regular Analysis
Run analysis after:
- Major code changes
- Before deployments
- After security incidents
- Monthly security reviews

### 2. Use Comprehensive Mode
For important assessments:
- Pre-mainnet deployment
- External audit preparation
- Security documentation
- Incident response planning

### 3. Save Reports
Keep historical reports:
- Track security improvements
- Compare risk over time
- Audit trail
- Compliance requirements

### 4. Review Simulations
Use attack scenarios for:
- Security team training
- Incident response drills
- Identifying monitoring gaps
- Improving runbooks

### 5. Share Appropriately
- **Developers:** Full HTML report
- **Security Team:** Full report + simulations
- **Executives:** Executive summary only
- **Auditors:** Complete analysis JSON

---

## 📚 Additional Resources

### Documentation Files
- `ADVANCED_ANALYSIS_README.md` - Detailed feature documentation
- `QUICK_START.md` - Quick reference guide
- `README.md` - Project overview

### Online Resources
- [Threat Modeling Guide](https://owasp.org/www-community/Threat_Modeling)
- [STRIDE Methodology](https://docs.microsoft.com/en-us/security/stride)
- [Smart Contract Security Best Practices](https://consensys.github.io/smart-contract-best-practices/)

### Support
For issues or questions:
1. Check this guide
2. Review error messages
3. Verify file requirements
4. Check configuration

---

## 🎯 Quick Reference

### Minimum Steps to Generate Report

1. **Launch CLI**
   ```bash
   ./analyze.sh  # or analyze.bat on Windows
   ```

2. **Load Threat Model**
   - Press `1`
   - Select file or enter path

3. **Run Comprehensive Analysis**
   - Press `4`
   - Wait ~2 minutes

4. **Generate HTML Report**
   - Press `5`
   - Press `1`
   - Open HTML file in browser

5. **Export to PDF**
   - In browser: Ctrl+P
   - Select "Save as PDF"
   - Done!

**Total Time:** ~5 minutes

---

## 📄 License & Usage

**Standalone Tool** - No dependencies on external services

**Privacy:** All analysis runs locally. No data sent externally.

**Requirements:**
- Python 3.7+
- Standard library only (no pip install needed)
- 100 MB disk space for reports

---

## 🎓 Tips & Tricks

### Keyboard Shortcuts
- **Ctrl+C** - Exit anytime (graceful shutdown)
- **Enter** - Continue after messages
- **Number keys** - Select menu options
- **0** - Back/Exit in submenus

### Batch Processing
To analyze multiple threat models:
1. Create separate directories
2. Copy CLI files to each
3. Run analysis in each directory

### CI/CD Integration
Add to your pipeline:
```bash
# Run quick analysis
python3 threat_analyzer_cli.py <<EOF
1
threat-model.json
3
0
EOF
```

### Custom Configuration
Pre-configure for teams:
1. Set up `analyzer_config.json`
2. Distribute with CLI tool
3. Team members use same settings

---

**Version 1.0** | Last Updated: 2025-11-24

*For questions or issues, refer to ADVANCED_ANALYSIS_README.md or contact your security team.*
