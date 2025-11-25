# Security Diff Analyzer Module

## Overview

The **Security Diff Analyzer** is a powerful module integrated into the Centrifuge Threat Modeling Tool that automatically analyzes git repository changes to identify security-relevant modifications, fixes, and potential vulnerabilities.

## Features

### ✨ Core Capabilities

1. **Automated Pattern Detection**
   - Authentication & Access Control changes
   - Arithmetic operations (overflow/underflow risks)
   - Reentrancy patterns
   - Input validation modifications
   - External calls and delegate calls
   - Money flow operations
   - Oracle/Pricing changes
   - Batch operations

2. **Commit Analysis**
   - Security-related commit detection
   - Fix commit tracking
   - Critical keyword identification
   - Author and timeline tracking

3. **Critical Security Checks**
   - NEW external calls detection
   - REMOVED require/assert statements (HIGH severity)
   - Access control visibility changes
   - Function modifier changes

4. **Comprehensive Reporting**
   - JSON format for programmatic access
   - Human-readable console output
   - Categorized findings by severity
   - File-level and pattern-level details

## Installation

### Prerequisites

- Python 3.7 or higher
- Git (must be in PATH)
- Centrifuge Protocol V3 repository

### Setup

1. **Verify Python Installation**
   ```bash
   python --version
   # or
   python3 --version
   ```

2. **Files in Your Threat Model Directory**
   - `security_diff_analyzer.py` - Main module
   - `run-security-diff.bat` - Windows launcher
   - `run-security-diff.sh` - Linux/Mac launcher
   - `SECURITY_DIFF_MODULE.md` - This documentation

3. **Configure Repository Path**

   Edit the launcher scripts to point to your repository:

   **Windows (run-security-diff.bat):**
   ```batch
   set "REPO_PATH=C:\Users\Erik\Desktop\Центрофугата\protocol-v3-3"
   ```

   **Linux/Mac (run-security-diff.sh):**
   ```bash
   REPO_PATH="../Центрофугата/protocol-v3-3"
   ```

## Usage

### Quick Start (Automated)

#### Windows
```batch
run-security-diff.bat
```

#### Linux/Mac
```bash
./run-security-diff.sh
```

### Interactive Menu

When you run the launcher, you'll see:

```
========================================
  Security Diff Analyzer
  Centrifuge Protocol V3
========================================

Select analysis option:

1. Quick Analysis (last 50 commits)
2. Monthly Analysis (last 30 days)
3. Full Analysis (last 4 months)
4. Custom date range
5. Compare with specific commit

Enter your choice (1-5):
```

### Option Details

1. **Quick Analysis** - Fast scan of recent changes (50 commits)
   - Best for: Daily/weekly checks
   - Time: ~30 seconds
   - Coverage: Recent changes only

2. **Monthly Analysis** - Last 30 days of commits
   - Best for: Regular monitoring
   - Time: ~1-2 minutes
   - Coverage: One month

3. **Full Analysis** - Last ~300 commits (4 months)
   - Best for: Comprehensive review
   - Time: ~3-5 minutes
   - Coverage: Extensive history

4. **Custom Date Range** - Specify start date
   - Best for: Specific period analysis
   - Example: "2025-07-01"

5. **Compare with Commit** - Compare against specific commit
   - Best for: Version comparison
   - Example: "abc1234def"

### Manual/Advanced Usage

#### Basic Command
```bash
python security_diff_analyzer.py \
    --repo "C:\Path\To\protocol-v3-3" \
    --old-ref HEAD~100 \
    --new-ref HEAD \
    --output report.json
```

#### Date-Based Analysis
```bash
python security_diff_analyzer.py \
    --repo "/path/to/protocol-v3-3" \
    --commits-since "2025-07-01" \
    --output july_analysis.json
```

#### Specific Commit Comparison
```bash
python security_diff_analyzer.py \
    --repo "/path/to/protocol-v3-3" \
    --old-ref abc1234 \
    --new-ref HEAD \
    --output version_comparison.json
```

## Output

### Console Output

The analyzer provides colorized console output:

- 🔵 **BLUE** - Informational messages
- 🟢 **GREEN** - Success/OK status
- 🟡 **YELLOW** - Warnings/Medium severity
- 🔴 **RED** - Critical/High severity

### Report Sections

1. **Metadata**
   - Analysis date and time
   - Repository path
   - Commit range analyzed
   - Number of commits and files

2. **Commit Analysis**
   - Total commits analyzed
   - Security-related commits
   - Fix commits
   - Detailed commit list

3. **Security Critical Findings**
   - New external calls (reentrancy risk)
   - Removed checks (HIGH severity)
   - Access control changes

4. **Pattern-Based Findings**
   - Authentication changes
   - Access control modifications
   - Arithmetic operations
   - Reentrancy patterns
   - Input validation
   - Cryptography usage
   - Money flow operations
   - Upgrade patterns
   - Oracle/Pricing
   - Batch operations

### JSON Report Structure

```json
{
  "metadata": {
    "analysis_date": "2025-11-25T...",
    "repo_path": "...",
    "old_ref": "HEAD~100",
    "new_ref": "HEAD",
    "commits_analyzed": 100,
    "files_changed": 45
  },
  "commit_analysis": {
    "security_related": [...],
    "fixes": [...],
    "total": 100
  },
  "pattern_findings": {
    "authentication": [...],
    "access_control": [...],
    "arithmetic": [...],
    ...
  },
  "security_critical": {
    "new_external_calls": [...],
    "removed_checks": [...],
    "access_control_changes": [...]
  },
  "changed_files": [...]
}
```

## Integration with Threat Modeling

### Workflow Integration

```
1. Pull Latest Code
   ↓
2. Run Security Diff Analyzer
   ↓
3. Review JSON Report
   ↓
4. Identify New Threats
   ↓
5. Update Threat Model JSON
   ↓
6. Run Threat Analyzer CLI
   ↓
7. Generate Updated Reports
```

### Step-by-Step Integration

#### 1. Run Security Diff Analysis

```batch
run-security-diff.bat
```

Choose option 3 (Full Analysis) for comprehensive review.

#### 2. Review Generated Report

```bash
# Windows
notepad security_reports\security_diff_full_YYYYMMDD_HHMMSS.json

# Linux/Mac
less security_reports/security_diff_full_YYYYMMDD_HHMMSS.json
```

#### 3. Extract Key Findings

Look for:
- **HIGH severity** removed checks
- **NEW** external calls
- **Access control** changes
- **Arithmetic** pattern changes

#### 4. Update Threat Model

Add new threats based on findings:

```json
{
  "id": "TH-NEW-001",
  "title": "Reentrancy via New Batch Callback",
  "category": "Reentrancy",
  "severity": "HIGH",
  "description": "New batch callback mechanism detected in commit abc1234",
  "affected_components": ["BatchRequestManager"],
  "source": "security_diff_analyzer",
  "detection_date": "2025-11-25"
}
```

#### 5. Run Full Threat Analysis

```bash
python threat_analyzer_cli.py --analyze-all
```

### Automated Integration (Advanced)

Create a combined script:

```batch
@echo off
echo Running Security Diff Analysis...
call run-security-diff.bat

echo.
echo Updating Threat Model...
REM Add your threat model update logic here

echo.
echo Running Threat Analysis...
python threat_analyzer_cli.py --analyze-all

echo.
echo Done!
```

## Understanding the Output

### Priority Classification

#### 🔴 HIGH Priority (Address Immediately)
- Removed require/assert statements
- New external calls without reentrancy protection
- Access control downgrades (e.g., internal → public)
- Critical keyword commits (vulnerability, exploit, emergency)

#### 🟡 MEDIUM Priority (Review Soon)
- Modified access control (same level but different pattern)
- New arithmetic operations
- Changed input validation
- Oracle/pricing modifications

#### 🔵 LOW Priority (Monitor)
- General refactoring
- Documentation changes
- Test modifications
- Non-security pattern changes

### Example Findings Interpretation

#### Finding: Removed Require Statement
```
File: src/core/hub/ShareClassManager.sol
Line: - require(amount > 0, "Invalid amount");
Severity: HIGH
```

**Action Required:**
1. Check why requirement was removed
2. Verify if validation moved elsewhere
3. Test edge cases (zero amount)
4. Add to threat model if vulnerability confirmed

#### Finding: New External Call
```
File: src/vaults/BatchRequestManager.sol
Line: + (bool success,) = msg.sender.call{value: amount}(data);
Type: external_call
```

**Action Required:**
1. Check for reentrancy protection
2. Verify state changes before/after call
3. Test callback reentrancy scenarios
4. Add threat if protection missing

#### Finding: Access Control Change
```
File: src/managers/NAVManager.sol
Old: function updatePrice() internal auth { }
New: function updatePrice() external { }
Type: visibility_change
```

**Action Required:**
1. Understand why visibility changed
2. Check if auth protection exists elsewhere
3. Verify who can call this function now
4. Test unauthorized access

## Common Use Cases

### Use Case 1: Post-Upgrade Security Review

After protocol upgrade:

```bash
# Compare current version with last release
python security_diff_analyzer.py \
    --repo "path/to/repo" \
    --old-ref v3.0.0 \
    --new-ref v3.1.0 \
    --output upgrade_v3.0_to_v3.1.json
```

**Review focus:**
- Breaking changes
- Security fixes
- New features
- Removed protections

### Use Case 2: Bug Bounty Hunting

Before starting bug bounty work:

```bash
# Get full recent history
run-security-diff.bat
# Choose option 3: Full Analysis
```

**Focus on:**
- Recently fixed issues (similar patterns elsewhere?)
- New features (testing needed)
- Access control changes (privilege escalation?)
- Arithmetic fixes (overflow/underflow elsewhere?)

### Use Case 3: Continuous Monitoring

Weekly security monitoring:

```bash
# Check last week's changes
python security_diff_analyzer.py \
    --repo "path/to/repo" \
    --commits-since "$(date -d '7 days ago' +%Y-%m-%d)" \
    --output weekly_$(date +%Y%m%d).json
```

**Create weekly checklist:**
- Review all HIGH severity findings
- Check new external calls
- Verify removed checks
- Update threat model

### Use Case 4: Audit Preparation

Before security audit:

```bash
# Full history since last audit
python security_diff_analyzer.py \
    --repo "path/to/repo" \
    --commits-since "2025-06-01" \
    --output pre_audit_analysis.json
```

**Prepare:**
- List of all changes
- Security-relevant commits
- Areas of focus
- Known issues

## Troubleshooting

### Issue: Python Not Found

**Windows:**
```batch
# Download from python.org
# Or use Microsoft Store
```

**Linux:**
```bash
sudo apt update
sudo apt install python3 python3-pip
```

**Mac:**
```bash
brew install python3
```

### Issue: Git Not Found

**Windows:**
```batch
# Download from git-scm.com
# Restart terminal after installation
```

**Linux:**
```bash
sudo apt install git
```

**Mac:**
```bash
brew install git
```

### Issue: Repository Not Found

Check path in launcher script:

```batch
# Windows: run-security-diff.bat
set "REPO_PATH=C:\Users\Erik\Desktop\Центрофугата\protocol-v3-3"

# Verify with:
dir "C:\Users\Erik\Desktop\Центрофугата\protocol-v3-3"
```

### Issue: Invalid Git Reference

```bash
# Check available refs
cd /path/to/repo
git log --oneline | head -20

# Use valid commit hash or HEAD~N
```

### Issue: No Solidity Files Found

```bash
# Verify .sol files exist
find /path/to/repo -name "*.sol" | head -10

# Or on Windows:
dir /s /b "C:\Path\To\Repo\*.sol"
```

### Issue: Unicode Path Errors (Windows)

```python
# If Cyrillic paths cause issues, use short path:
import subprocess
result = subprocess.check_output(['cmd', '/c', 'for %I in ("<path>") do @echo %~sI'])
# Use the short path returned
```

## Performance

### Timing Estimates

- **Quick (50 commits)**: 10-30 seconds
- **Monthly (30 days)**: 30-90 seconds
- **Full (300 commits)**: 2-5 minutes
- **Full (1000+ commits)**: 5-15 minutes

### Optimization Tips

1. **Use specific commit ranges** instead of large HEAD~N
2. **Filter by file patterns** in git diff (modify script)
3. **Run incrementally** rather than full history
4. **Use SSD** for faster git operations

## Advanced Features

### Custom Pattern Addition

Edit `security_diff_analyzer.py`:

```python
SECURITY_PATTERNS = {
    'authentication': [...],
    'my_custom_pattern': [
        r'myPattern1',
        r'myPattern2'
    ]
}
```

### Custom Severity Rules

```python
def assess_severity(finding):
    if 'critical' in finding['file'].lower():
        return 'CRITICAL'
    if finding['type'] == 'removed_check':
        return 'HIGH'
    return 'MEDIUM'
```

### Integration with CI/CD

```yaml
# .github/workflows/security-diff.yml
name: Security Diff Analysis
on: [push, pull_request]
jobs:
  analyze:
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

## Best Practices

### 1. Regular Analysis
- Run weekly for active development
- Run before starting bug bounty
- Run after each release

### 2. Systematic Review
- Always check HIGH severity first
- Cross-reference with audit reports
- Document findings in threat model

### 3. Version Control
- Keep analysis reports in git
- Track findings over time
- Compare reports between versions

### 4. Team Collaboration
- Share reports with team
- Discuss findings in reviews
- Update threat model collaboratively

### 5. Continuous Improvement
- Add new patterns as needed
- Refine severity classification
- Improve automation

## FAQ

**Q: How often should I run this?**
A: Weekly for active projects, before bug bounty sessions, after releases.

**Q: Can I run this on any git repository?**
A: Yes, but it's optimized for Solidity smart contracts.

**Q: What if I don't have Python?**
A: See INSTALL_PYTHON.md in the threat model directory.

**Q: How do I interpret the findings?**
A: See "Understanding the Output" section above.

**Q: Can I automate this?**
A: Yes, see "Integration with CI/CD" section.

**Q: Does this replace manual audits?**
A: No, it supplements manual review by highlighting areas of concern.

## Support & Resources

### Documentation
- [Threat Modeling Tool README](README.md)
- [CLI Guide](CLI_GUIDE.md)
- [Python Installation](INSTALL_PYTHON.md)

### Centrifuge Resources
- [Protocol Documentation](https://docs.centrifuge.io/)
- [GitHub Repository](https://github.com/centrifuge/protocol-v3)
- [Audit Reports](../protocol-v3-3/docs/audits/)

### Getting Help
1. Check troubleshooting section
2. Review error messages carefully
3. Verify prerequisites installed
4. Check file paths are correct

## Changelog

### Version 1.0 (2025-11-25)
- Initial release
- Automated pattern detection
- Commit analysis
- Critical security checks
- JSON reporting
- Windows/Linux launchers
- Integration with threat modeling tool

## License

Part of Centrifuge Threat Modeling Tool
Compatible with Centrifuge Protocol V3 licensing

---

**Version:** 1.0
**Last Updated:** November 25, 2025
**Maintainer:** Centrifuge Threat Modeling Tool
