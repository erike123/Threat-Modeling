# Centrifuge V3 Threat Model - Filtered Analysis

This directory contains tools to filter the Centrifuge V3 threat model to focus on **in-scope vulnerabilities only**.

## Files

- `threat-model.json` - Full threat model data (748 threats)
- `viewer.html` - Original visualization (all threats)
- **`viewer-filtered.html`** - ⭐ **NEW: Interactive filtered viewer (in-scope only)**
- **`scope-config.json`** - ⭐ **NEW: Scope configuration**
- **`filter_threats.py`** - ⭐ **NEW: Python script to generate filtered reports**
- `THREAT_MODEL.md` - Original markdown report

## Quick Start

### Option 1: Interactive HTML Viewer (Recommended)

1. Open `viewer-filtered.html` in your browser
2. Use the filter chips to focus on specific vulnerability types
3. Search for contracts, functions, or keywords
4. Export filtered results as JSON

**Features:**
- ✅ Automatically filters out-of-scope items
- ✅ Highlights 9 priority vulnerability types
- ✅ Real-time search and filtering
- ✅ Export filtered results

### Option 2: Python Script (Generate Reports)

```bash
# Navigate to the directory
cd Desktop/centrifuge-threat-model

# Run the filter script
python filter_threats.py
```

**Output:**
- `filtered-threats.json` - Filtered threat data
- `FILTERED_THREATS.md` - Markdown report with in-scope threats only

## Out of Scope Items (Automatically Filtered)

The following are excluded from analysis:

- ❌ Everything from previous V3 audits
- ❌ Hub and Balance Sheet Managers (fully trusted)
- ❌ Griefing on Hub.createPool
- ❌ Arbitrage between assets (solved by identity valuation)
- ❌ Cross-chain message timing/ordering issues (EXCEPT token loss)
- ❌ GasService estimation issues
- ❌ Subsidized funds spam
- ❌ AsyncRequest._withdraw() price timing
- ❌ Root.relySchedule timelock bypass
- ❌ Fee-on-transfer, ERC777, rebasing tokens
- ❌ Theoretical issues without PoC

## Priority Vulnerability Types (In-Scope)

The tool actively searches for these 9 critical vulnerability types:

### 1. 🔴 Storage Layout Issues
- Incorrect storage layout on upgrade
- Storage slot collisions in proxy upgrades
- **Focus:** Upgradeable contracts, Proxies

### 2. 🔴 Proxy Logic Misalignment
- Proxy and implementation logic mismatches
- Delegatecall issues
- Initialization problems
- **Focus:** Hub, Spoke, all Proxy contracts

### 3. 🔴 Access Control Bypass
- Missing or bypassable access controls
- Factory authorization issues
- **Focus:** Root, Auth, Guardian, all Factory contracts

### 4. 🔴 Edge-Case Insolvency
- Insolvency during rapid withdrawals
- Liquidity race conditions
- **Focus:** AsyncVault, BalanceSheet, Escrow, all Managers

### 5. 🔴 Precision Loss
- Rounding errors over time
- Arithmetic overflow/underflow
- **Focus:** PricingLib, Valuation, Accounting, BalanceSheet

### 6. 🔴 Stale Price Oracle
- Price manipulation via stale oracles
- Sandwich attacks
- MEV exploitation
- **Focus:** Valuation contracts, PricingLib

### 7. 🔴 Batched Deposit Queue Manipulation
- Queue manipulation attacks
- Griefing batched deposits
- **Focus:** AsyncVault, ShareClassManager

### 8. 🔴 Vault Initialization Race
- Race conditions during initialization
- Front-running vault creation
- **Focus:** All Vault contracts, Factory contracts

### 9. 🔴 Token Loss in Cross-Chain
- Token stuck or lost in cross-chain operations
- Bridge message failures
- **Exception to cross-chain timing exclusion**
- **Focus:** Gateway, Adapters, MessageProcessor

## Using the Interactive Viewer

### Filtering by Priority Vulnerability

1. Click on any priority chip (e.g., "Storage Layout Issues")
2. The threat list will show only matching threats
3. Click multiple chips to combine filters
4. Reset filters with the "Reset All Filters" button

### Filtering by Severity

- **Critical** - Most severe issues
- **High** - Significant security risks (default: ON)
- **Medium** - Moderate risks (default: ON)
- **Low** - Minor issues

### Search Functionality

Use the search box to find:
- Contract names (e.g., "AsyncVault")
- Function names (e.g., "requestDeposit")
- Keywords (e.g., "reentrancy", "overflow")

### Exporting Results

1. Apply your desired filters
2. Click "Export Filtered Results"
3. Download JSON file with only visible threats
4. Share with your team or import into other tools

## Statistics

The viewer shows:
- **Total Threats** - All threats in original model
- **In-Scope** - After filtering out-of-scope items
- **Priority Vulnerabilities** - Matching the 9 focus areas
- **Critical/High Severity** - High-impact in-scope threats

## Customizing the Scope

Edit `scope-config.json` to:
- Add/remove out-of-scope categories
- Modify priority vulnerability definitions
- Update keywords and contract patterns

Then refresh the viewer or re-run the Python script.

## Python Script Usage

### Requirements

```bash
pip install python  # Python 3.7+, no additional packages needed
```

### Run

```bash
python filter_threats.py
```

### Output Files

1. **filtered-threats.json** - Machine-readable filtered data
   - Metadata (counts, timestamps)
   - Priority vulnerabilities by category
   - All in-scope threats
   - Out-of-scope threats (for reference)

2. **FILTERED_THREATS.md** - Human-readable report
   - Executive summary
   - Priority vulnerability tables
   - High/critical severity threats
   - Limited to top findings per category

## Tips for Auditors

1. **Start with Priority Filters** - Click all 9 priority chips to see only critical vulnerability types
2. **Focus on High Severity** - Enable only "Critical" and "High" severity filters
3. **Contract-Specific Review** - Search for specific contracts you're auditing
4. **Export Your Findings** - Use the export feature to save filtered results
5. **Cross-Reference** - Compare with `scope-config.json` to ensure alignment with audit scope

## Questions?

- Check `scope-config.json` for detailed scope definitions
- Review the filter logic in `viewer-filtered.html` (JavaScript section)
- Run `filter_threats.py` to see command-line output statistics

---

**Last Updated:** 2025-11-24
**Threat Model Version:** Centrifuge V3
**Total Contracts Analyzed:** 172
**Original Threat Count:** 748
