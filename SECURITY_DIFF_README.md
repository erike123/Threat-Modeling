# 🔍 Security Diff Analyzer - Quick Start Guide

## What is This?

The **Security Diff Analyzer** is an automated tool that analyzes changes in the Centrifuge Protocol V3 codebase to identify security-relevant modifications. It's now integrated into your threat modeling workflow!

## ⚡ Quick Start

### Windows Users

**Double-click or run:**
```batch
run-security-diff.bat
```

### Linux/Mac Users

```bash
./run-security-diff.sh
```

### Choose Your Analysis Type

```
1. Quick Analysis (last 50 commits) - ⚡ Fast
2. Monthly Analysis (last 30 days) - 📅 Recent
3. Full Analysis (last 4 months) - 🔍 Comprehensive ⭐ RECOMMENDED
4. Custom date range - 🎯 Specific
5. Compare with specific commit - 📊 Version comparison
```

**For first time: Choose option 3 (Full Analysis)**

## 📂 Where Are the Reports?

Reports are saved in:
```
centrifuge-threat-model/
  └── security_reports/
      ├── security_diff_full_20251125_143000.json
      └── summary_full_20251125_143000.txt
```

## 🎯 What Does It Find?

### 🔴 Critical (Fix Immediately)
- ❌ Removed `require()` or `assert()` statements
- ⚠️ New external calls (reentrancy risk)
- 🔓 Access control downgrades

### 🟡 Important (Review Soon)
- 🔄 Modified authentication
- ➗ Arithmetic operations
- 🎯 Input validation changes

### 🔵 Monitor
- 📝 Code refactoring
- 📚 Documentation updates
- ✅ Test changes

## 📊 Understanding the Output

### Example: Removed Check (HIGH SEVERITY)
```
🔴 File: src/core/hub/ShareClassManager.sol
   Line: - require(amount > 0, "Invalid amount");
   Severity: HIGH
```

**What to do:**
1. ✅ Check why it was removed
2. ✅ Verify validation exists elsewhere
3. ✅ Test with zero amount
4. ✅ Add to threat model if needed

### Example: New External Call
```
🟡 File: src/vaults/BatchRequestManager.sol
   Line: + (bool success,) = msg.sender.call{value: amount}(data);
   Type: external_call
```

**What to do:**
1. ✅ Check reentrancy protection
2. ✅ Verify state changes
3. ✅ Test callback attacks
4. ✅ Update threat model

## 🔗 Integration with Your Threat Model

### Workflow

```
1. Run Security Diff Analyzer
   ↓
2. Review JSON Report
   ↓
3. Identify New Threats
   ↓
4. Update threat-model.json
   ↓
5. Run Threat Analyzer CLI
   ↓
6. Generate Updated Reports
```

### Adding Findings to Threat Model

```json
{
  "id": "TH-NEW-001",
  "title": "Reentrancy via New Batch Callback",
  "category": "Reentrancy",
  "severity": "HIGH",
  "description": "Detected in commit abc1234",
  "affected_components": ["BatchRequestManager"],
  "source": "security_diff_analyzer",
  "detection_date": "2025-11-25"
}
```

## 🛠️ Common Issues & Solutions

### ❌ "Python not found"

**Windows:**
- See `INSTALL_PYTHON.md` in this directory
- Or download from [python.org](https://python.org)

**Linux:**
```bash
sudo apt install python3
```

**Mac:**
```bash
brew install python3
```

### ❌ "Repository not found"

Edit the script and update path:

**Windows (run-security-diff.bat):**
```batch
set "REPO_PATH=C:\Users\YourName\Desktop\protocol-v3-3"
```

**Linux/Mac (run-security-diff.sh):**
```bash
REPO_PATH="/path/to/protocol-v3-3"
```

### ❌ "Git not found"

**Windows:** Download from [git-scm.com](https://git-scm.com)

**Linux:**
```bash
sudo apt install git
```

**Mac:**
```bash
brew install git
```

## 📖 Full Documentation

For detailed information, see:
- **[SECURITY_DIFF_MODULE.md](SECURITY_DIFF_MODULE.md)** - Complete documentation
- **[security_diff_analyzer.py](security_diff_analyzer.py)** - Python module source

## 💡 Pro Tips

1. **Run Weekly** - Keep track of changes regularly
2. **Before Bug Bounty** - Get up to speed on recent changes
3. **After Updates** - Check what changed
4. **Compare Versions** - Use option 5 for version diffs

## 🎓 Learning Mode

### First Time Using?

1. Run **Full Analysis** (option 3)
2. Open the generated **JSON report**
3. Look for 🔴 **HIGH severity** items
4. Check the **commit messages** for context
5. Review the **changed files** list

### Pattern Recognition

After a few runs, you'll learn to spot:
- **Fix commits** - Learn from what was fixed
- **Hotspot files** - Frequently changed = higher risk
- **Pattern changes** - Security pattern evolution

## 📞 Need Help?

1. Check **[SECURITY_DIFF_MODULE.md](SECURITY_DIFF_MODULE.md)** for detailed docs
2. Review **troubleshooting section** in module docs
3. Check error messages carefully
4. Verify file paths are correct

## 🚀 Next Steps

After running analysis:

1. ✅ Review the summary output
2. ✅ Open JSON report in editor
3. ✅ Identify HIGH severity findings
4. ✅ Update your threat model
5. ✅ Run threat analyzer CLI
6. ✅ Document your findings

## 📈 Advanced Usage

### Custom Date Range

```bash
python security_diff_analyzer.py \
    --repo "C:\Path\To\protocol-v3-3" \
    --commits-since "2025-07-01" \
    --output july_analysis.json
```

### Compare Specific Commits

```bash
python security_diff_analyzer.py \
    --repo "C:\Path\To\protocol-v3-3" \
    --old-ref abc1234 \
    --new-ref def5678 \
    --output comparison.json
```

### Automated Monitoring

Create a scheduled task (Windows) or cron job (Linux/Mac) to run weekly.

## 📊 What Gets Detected?

### Security Patterns
- 🔐 Authentication changes
- 🛡️ Access control modifications
- ➗ Arithmetic operations
- 🔄 Reentrancy patterns
- ✅ Input validation
- 🔑 Cryptography usage
- 💰 Money flow operations
- 🔄 Upgrade patterns
- 📊 Oracle/Pricing
- 📦 Batch operations

### Critical Checks
- ❌ Removed `require` statements
- ⚠️ New external calls
- 🔓 Access control changes
- 🔄 Function visibility changes

## 🎯 Focus Areas for Bug Bounty

Based on recent analysis, focus on:

1. **Batch Callback System** - NEW feature, reentrancy risk
2. **Share Transfer Logic** - Recent underflow fix
3. **Access Control Changes** - Auth removed from some managers
4. **Gas Management** - New multiplier in adapters
5. **Guardian Split** - ProtocolGuardian vs OpsGuardian

## 📝 Example Session

```
> run-security-diff.bat

========================================
  Security Diff Analyzer
  Centrifuge Protocol V3
========================================

Select analysis option:
1. Quick Analysis (last 50 commits)
2. Monthly Analysis (last 30 days)
3. Full Analysis (last 4 months)     ← Choose this
4. Custom date range
5. Compare with specific commit

Enter your choice (1-5): 3

Running full analysis (~4 months)...

[*] Starting security diff analysis...
[*] Found 299 commits in range
[*] Security-related commits: 57
[*] Fix commits: 42
[*] Analyzing 150 changed Solidity files...

========================================
  Analysis Complete!
========================================

Reports generated:
  JSON: security_reports\security_diff_full_20251125_143000.json
  Summary: security_reports\summary_full_20251125_143000.txt

Next steps:
  1. Review the JSON report
  2. Check HIGH severity findings
  3. Update threat model
  4. Run threat analyzer CLI
```

## ✅ Checklist

Before starting bug bounty:
- [ ] Run security diff analyzer
- [ ] Review HIGH severity findings
- [ ] Check recent fix commits
- [ ] Identify new features
- [ ] Update threat model
- [ ] Run threat analyzer CLI
- [ ] Document focus areas

---

**Quick Links:**
- 📚 [Full Documentation](SECURITY_DIFF_MODULE.md)
- 🐍 [Python Module](security_diff_analyzer.py)
- 🪟 [Windows Launcher](run-security-diff.bat)
- 🐧 [Unix Launcher](run-security-diff.sh)
- 📊 [Main Threat Model](README.md)

**Version:** 1.0
**Last Updated:** November 25, 2025
