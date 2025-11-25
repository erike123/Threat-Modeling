# 🛡️ Universal Web3 Threat Analyzer - Complete Guide

## Works with ANY Web3/DeFi/Smart Contract Project

**Version:** 2.0
**Platform:** Windows, macOS, Linux
**Requirements:** Python 3.7+ (No other dependencies!)

---

## 🎯 What's New in Version 2.0

### ✅ Completely Generic
- ❌ No more "Centrifuge V3" hardcoded text
- ✅ Works with **ANY** Web3 project
- ✅ Custom project names
- ✅ Multi-project support

### ✅ Automatic Threat Model Generation
- 🚀 **NEW:** Analyze Solidity source code directly
- 🚀 **NEW:** Automatic threat detection
- 🚀 **NEW:** Generate threat-model.json from contracts
- ✅ No manual threat model creation needed!

### ✅ Enhanced Features
- Project wizard for easy setup
- Recent projects list
- Project-specific reports
- Improved navigation

---

## 🚀 Quick Start

### Launch the Universal Analyzer

**Windows:**
```cmd
cd Desktop\centrifuge-threat-model
analyze-universal.bat
```

**Mac/Linux:**
```bash
cd ~/Desktop/centrifuge-threat-model
./analyze-universal.sh
```

**Direct Python:**
```bash
python universal_threat_analyzer.py
# or
python3 universal_threat_analyzer.py
```

---

## 📋 Two Ways to Use

### Option 1: Generate Threat Model from Source Code (NEW!)

**Best for:** You have Solidity contracts and want automatic analysis

```bash
# 1. Launch CLI
./analyze-universal.sh

# 2. Select: 1. New Project Wizard
# 3. Enter project name: "MyDeFiProject"
# 4. Choose: "I have Solidity source code"
# 5. Enter path: "./my-project/contracts"

# Tool automatically:
# - Scans all .sol files
# - Extracts contracts, functions, variables
# - Detects vulnerabilities
# - Generates threat-model.json
# - Ready for analysis!
```

### Option 2: Load Existing Threat Model

**Best for:** You already have a threat-model.json file

```bash
# 1. Launch CLI
./analyze-universal.sh

# 2. Select: 3. Load Existing Threat Model
# 3. Select your threat-model.json file
# 4. Ready for analysis!
```

---

## 🎮 Complete Workflow Example

### Analyzing a New Project (Uniswap V4)

```bash
# Step 1: Launch
./analyze-universal.sh

# Step 2: New Project Wizard
Select: 1

# Step 3: Enter Details
Project name: Uniswap V4
Choose: 1 (I have source code)
Path: ./uniswap-v4/src

# Step 4: Wait for Analysis
🔍 Analyzing project: Uniswap V4
📁 Path: ./uniswap-v4/src

Found 45 Solidity files

  Analyzing: PoolManager.sol...
  Analyzing: SwapRouter.sol...
  ... (analyzing all contracts)

✅ Analysis complete!
   Contracts: 45
   Threats: 287

✓ Threat model generated: uniswap-v4-threats.json
   Contracts: 45
   Threats: 287

# Step 5: Run Security Analysis
Select: 5 (Run Security Analysis)
Select: 2 (Comprehensive)

# Wait ~2 minutes...

✓ Analysis Complete!
  Project: Uniswap V4
  Contracts: 45
  Threats: 287
  Critical Vectors: 8
  High Risk: 15
  Overall Risk: HIGH

# Step 6: Generate Reports
Select: 6 (Generate Reports)
Select: 1 (HTML Report)

✓ HTML report created: reports/report_uniswap_v4_20251124_103045.html

# Step 7: View in Browser
Open the HTML file → Professional 50-70 page security report!
```

---

## 📊 Automatic Threat Detection

### What the Analyzer Finds Automatically

#### 1. Reentrancy Vulnerabilities
```solidity
// Detects:
function withdraw() external {
    // External call without reentrancy guard
    (bool success, ) = msg.sender.call{value: amount}("");
    balances[msg.sender] = 0;  // State change after call
}

// Generates threat:
// "Function withdraw has external calls without reentrancy protection"
```

#### 2. Missing Access Control
```solidity
// Detects:
function mint(address to, uint amount) public {
    // No onlyOwner or auth modifier
    _mint(to, amount);
}

// Generates threat:
// "Sensitive function mint lacks access control"
```

#### 3. Oracle Issues
```solidity
// Detects:
function getPrice() public view returns (uint) {
    return oracle.latestPrice();  // No staleness check
}

// Generates threat:
// "Oracle price usage without staleness check"
```

#### 4. Upgradeable Contract Issues
```solidity
// Detects:
contract MyContract is Upgradeable {
    function initialize() public {
        // Missing initializer modifier
        owner = msg.sender;
    }
}

// Generates threat:
// "Initialize function without initializer modifier"
```

#### 5. Math/Precision Issues
```solidity
// Detects:
function calculate() public {
    unchecked {
        result = a * b / c;  // Unchecked arithmetic
    }
}

// Generates threat:
// "Unchecked arithmetic blocks present"
```

#### 6. DoS Vulnerabilities
```solidity
// Detects:
function processAll() public {
    for (uint i = 0; i < users.length; i++) {  // Unbounded loop
        process(users[i]);
    }
}

// Generates threat:
// "Loops present - verify gas limits and bounded iterations"
```

#### 7. Privilege Escalation
```solidity
// Detects:
function transferOwnership(address newOwner) public onlyOwner {
    owner = newOwner;  // No two-step transfer
}

// Generates threat:
// "Ownership transfer without two-step process"
```

---

## 🎯 Menu Structure

```
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║       🛡️  UNIVERSAL WEB3 THREAT ANALYZER CLI  🛡️              ║
║                                                              ║
║      Smart Contract Security Analysis for Any Project       ║
║                    Version 2.0                               ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝

Current Project:
  Name: My Web3 Project
  Threat Model: Not loaded
  Output Directory: reports
  Last Run: Never

============================================================
MAIN MENU
============================================================

  1. 🚀 New Project Wizard
  2. 📂 Generate Threat Model from Source Code
  3. 🔍 Load Existing Threat Model
  4. ⚙️  Configure Settings
  5. 🛡️  Run Security Analysis
  6. 📊 Generate Reports
  7. 🎯 Attack Simulation Wizard
  8. 📁 View Previous Reports
  9. 📋 Recent Projects
  0. 💡 Help & Documentation
  Q. 🚪 Exit
```

---

## 🆕 New Features Explained

### 1. 🚀 New Project Wizard

**What it does:** Guides you through setting up a new project

**Steps:**
1. Enter project name
2. Choose input method:
   - Solidity source code (auto-generate)
   - Existing threat model
   - Skip for now
3. Provide file paths
4. Automatic setup and configuration

**Example:**
```
Enter project name: Compound V3

How would you like to provide contract data?
  1. I have Solidity source code (auto-generate)
  2. I have an existing threat-model.json
  3. Skip for now

Select: 1

Enter path to source code: ./compound-v3/contracts

✓ Path validated
Generating threat model...

✓ Project setup complete!
  Threat model: compound-v3-threats.json
  Contracts: 67
  Threats: 412
```

### 2. 📂 Generate Threat Model from Source Code

**What it does:** Analyzes Solidity contracts and creates threat model

**Input:** Path to Solidity source code
**Output:** threat-model.json with all detected threats

**Supported Patterns:**
- Contract definitions
- Function visibility and modifiers
- State variables
- External calls
- Inheritance
- Common vulnerability patterns

**Example:**
```
Project name: AAVE V3
Path to contracts: ./aave-v3/contracts

🔍 Analyzing project: AAVE V3
Found 89 Solidity files

  Analyzing: Pool.sol... ✓
  Analyzing: PoolConfigurator.sol... ✓
  Analyzing: AToken.sol... ✓
  ...

✅ Analysis complete!
   Contracts: 89
   Threats: 534

✓ Threat Model Generated!
   Output: aave-v3-threats.json
```

### 3. 📋 Recent Projects

**What it does:** Shows list of recently analyzed projects

**Features:**
- Tracks last 10 projects
- Quick project switching
- Project history

### 4. Multi-Project Support

**What it does:** Manage multiple projects

**Features:**
- Separate threat models per project
- Project-specific reports
- Easy switching between projects

---

## 🔍 Threat Detection Categories

### Detected Automatically:

| Category | Examples | Severity |
|----------|----------|----------|
| **Reentrancy** | External calls without guards | Critical |
| **Access Control** | Missing onlyOwner modifiers | High |
| **Oracle Issues** | No staleness checks | High |
| **Upgrade Issues** | Storage layout problems | Critical |
| **Math Issues** | Precision loss, overflow | Medium |
| **DoS** | Unbounded loops, gas issues | Medium |
| **Privilege** | Role management issues | High |

### Attack Vectors Applied (25+):

All attack vectors from advanced analyzer:
- Financial (Oracle, MEV, Front-running)
- Technical (Reentrancy, Proxy issues)
- Governance (Access control, Privileges)
- Cross-chain (Bridge failures, State desync)
- Oracle (Manipulation, Staleness)

---

## 📁 File Structure

```
centrifuge-threat-model/
│
├── 🎯 NEW LAUNCHER:
│   ├── analyze-universal.bat        (Windows)
│   ├── analyze-universal.sh         (Mac/Linux)
│   └── universal_threat_analyzer.py (Main CLI v2.0)
│
├── 🆕 NEW ANALYZER:
│   └── contract_analyzer.py         (Solidity parser & threat detector)
│
├── 🔧 EXISTING:
│   ├── advanced_threat_analyzer.py  (Attack vector analysis)
│   ├── report_generator.html        (HTML reports)
│   └── scope-config.json            (Filter config)
│
├── 📚 DOCUMENTATION:
│   ├── UNIVERSAL_GUIDE.md           (This file)
│   ├── CLI_GUIDE.md                 (Detailed guide)
│   └── START_HERE.md                (Quick start)
│
└── 📁 OUTPUT:
    ├── analyzer_config.json         (Settings)
    ├── *-threats.json               (Generated threat models)
    └── reports/                     (Analysis reports)
```

---

## 🎯 Use Cases

### Use Case 1: Auditing a New Project

```bash
# You receive Solidity code for audit
1. Launch CLI
2. New Project Wizard
3. Enter project name and source path
4. Tool generates threat model automatically
5. Run comprehensive analysis
6. Generate HTML report
7. Share with client
```

**Time:** 10 minutes
**Result:** Complete security assessment

### Use Case 2: Security Review

```bash
# Quick security check during development
1. Launch CLI
2. Generate threat model from ./contracts
3. Run quick analysis
4. Review critical findings
5. Fix issues
6. Re-analyze
```

**Time:** 2 minutes per iteration
**Result:** Continuous security feedback

### Use Case 3: Multiple Projects

```bash
# Managing several projects
1. Launch CLI
2. New Project Wizard for Project A
3. Analyze and generate reports
4. Recent Projects → Switch to Project B
5. Analyze Project B
6. Compare results
```

**Time:** 5 minutes per project
**Result:** Multi-project security overview

---

## 💡 Pro Tips

### Tip 1: Organize by Project
```bash
# Create project-specific directories
mkdir uniswap-analysis
cd uniswap-analysis
./analyze-universal.sh
# Analyzes Uniswap

mkdir aave-analysis
cd aave-analysis
./analyze-universal.sh
# Analyzes AAVE
```

### Tip 2: Batch Analysis
```bash
# Analyze multiple contract directories
for dir in project1 project2 project3; do
    echo "Analyzing $dir..."
    python3 contract_analyzer.py ./$dir/contracts $dir
done
```

### Tip 3: Custom Threat Detection

Edit `contract_analyzer.py` to add custom patterns:

```python
def detect_custom_issues(self, contract: Dict, source: str) -> List[Dict]:
    """Detect your custom vulnerability patterns"""
    threats = []

    # Add your custom detection logic
    if 'your_pattern' in source:
        threats.append({
            'id': 'CUSTOM-001',
            'severity': 'high',
            'description': 'Your custom vulnerability',
            'mitigation': 'Your mitigation advice'
        })

    return threats
```

### Tip 4: CI/CD Integration

```yaml
# .github/workflows/security-analysis.yml
name: Security Analysis
on: [push]
jobs:
  analyze:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Run Threat Analyzer
        run: |
          python3 contract_analyzer.py ./contracts MyProject
          python3 universal_threat_analyzer.py << EOF
          3
          1
          5
          2
          0
          EOF
      - name: Upload Reports
        uses: actions/upload-artifact@v2
        with:
          name: security-reports
          path: reports/
```

---

## 🔧 Customization

### Add Custom Vulnerabilities

Edit `contract_analyzer.py`:

```python
# In detect_threats() method, add:
threats.extend(self.detect_flash_loan_attacks(contract, source, threat_id))

# Then implement:
def detect_flash_loan_attacks(self, contract: Dict, source: str, start_id: int):
    """Detect flash loan attack vectors"""
    threats = []

    if 'flashLoan' in source and 'require' not in source:
        threats.append({
            'id': f"{contract['name']}-FLASH-{start_id}",
            'severity': 'high',
            'category': 'Financial',
            'description': 'Flash loan without validation',
            'mitigation': 'Add flash loan protection checks'
        })

    return threats
```

### Customize Attack Vectors

Edit `advanced_threat_analyzer.py`:

```python
ATTACK_VECTORS = {
    'custom': {
        'name': 'Custom Attack Category',
        'severity': 'HIGH',
        'vectors': [
            {
                'id': 'CUSTOM-001',
                'name': 'Your Custom Attack',
                'affected_contracts': ['YourContract'],
                # ...
            }
        ]
    }
}
```

---

## 🆚 Comparison: v1.0 vs v2.0

| Feature | v1.0 (Centrifuge) | v2.0 (Universal) |
|---------|-------------------|------------------|
| Project Support | Centrifuge V3 only | ANY Web3 project ✓ |
| Threat Model Input | Manual JSON only | Auto-generate from code ✓ |
| Project Names | Hardcoded | Custom names ✓ |
| Multi-Project | No | Yes ✓ |
| Source Code Analysis | No | Yes ✓ |
| Auto Threat Detection | No | Yes ✓ |
| Recent Projects | No | Yes ✓ |
| Project Wizard | No | Yes ✓ |

---

## 🚀 Quick Commands

### Generate Threat Model (Standalone)
```bash
python contract_analyzer.py ./my-project/contracts "My Project"
# Output: threat-model.json
```

### Full Analysis (One Command)
```bash
# Generate + Analyze + Report
python contract_analyzer.py ./contracts "MyProject" && \
python universal_threat_analyzer.py <<EOF
3
1
5
2
6
1
Q
EOF
```

### Batch Process Multiple Projects
```bash
for project in uniswap aave compound; do
    python contract_analyzer.py ./$project/contracts $project
    echo "$project analysis complete"
done
```

---

## 📊 Example Output

### Threat Model Generation
```
🔍 Analyzing project: Compound V3
📁 Path: ./compound-v3/contracts

Found 67 Solidity files

  Analyzing: Comet.sol...
  Analyzing: CometCore.sol...
  Analyzing: CometMath.sol...
  ... (analyzing all files)

✅ Analysis complete!
   Contracts: 67
   Threats: 412

Threat Breakdown:
  Critical: 12
  High: 48
  Medium: 156
  Low: 196

✓ Threat model saved: compound-v3-threats.json
```

### Security Analysis
```
Running COMPREHENSIVE Analysis
Project: Compound V3

Loading threat model....... ✓
Analyzing attack vectors....... ✓
Categorizing risks....... ✓
Mapping MEV exploitation paths....... ✓
Analyzing oracle vulnerabilities....... ✓
Mapping cross-chain vectors....... ✓
Analyzing privilege escalation....... ✓
Generating attack simulations....... ✓
Creating incident response runbooks....... ✓
Building executive briefing....... ✓

✓ Analysis Complete!

Summary:
  Project: Compound V3
  Contracts: 67
  Threats: 412
  Critical Vectors: 12
  High Risk: 18
  Overall Risk: HIGH
```

---

## 🎓 Learn More

### Documentation Files
- **UNIVERSAL_GUIDE.md** - This file (complete guide)
- **CLI_GUIDE.md** - Original CLI documentation
- **START_HERE.md** - Quick start for beginners
- **ADVANCED_ANALYSIS_README.md** - Feature details

### Example Projects

Try analyzing these popular projects:
1. **Uniswap V4** - DEX protocol
2. **AAVE V3** - Lending protocol
3. **Compound V3** - Money market
4. **Curve** - StableSwapAMM
5. **Your own project!**

---

## ❓ FAQ

**Q: Does this work with my project?**
A: Yes! Works with ANY Solidity-based Web3 project.

**Q: Do I need to write the threat model manually?**
A: No! Just point it to your Solidity source code.

**Q: Can I use this for multiple projects?**
A: Yes! Use the New Project Wizard for each project.

**Q: How accurate is the automatic detection?**
A: Detects common patterns. Manual review still recommended for production.

**Q: Can I customize the detection rules?**
A: Yes! Edit `contract_analyzer.py` to add custom patterns.

**Q: Does it work offline?**
A: Yes! Completely offline (except HTML diagrams which need CDN).

**Q: How long does analysis take?**
A: 30 seconds (quick) to 2 minutes (comprehensive).

**Q: What if I find a false positive?**
A: Edit the generated threat-model.json to remove or adjust threats.

---

## 🎉 You're Ready!

**Launch Command:**
```bash
./analyze-universal.sh    # Mac/Linux
analyze-universal.bat      # Windows
```

**First Steps:**
1. Press `1` - New Project Wizard
2. Enter your project name
3. Provide source code path
4. Let tool auto-generate threat model
5. Run comprehensive analysis
6. Generate HTML report

**Time to First Report:** 5-10 minutes
**Result:** Professional security assessment for YOUR project!

---

**Version 2.0** | Created: 2025-11-24

*Universal. Generic. Works with ANY Web3 project!* 🌐
