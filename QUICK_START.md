# Quick Start - Filtered Threat Model

## 🚀 Immediate Use (No Installation Required)

### Open the Filtered Viewer

1. Navigate to: `Desktop/centrifuge-threat-model/`
2. **Double-click `viewer-filtered.html`**
3. Opens in your default browser - that's it!

## What You'll See

### Dashboard
- Total threats: 748
- In-scope threats (after filtering)
- Priority vulnerability matches
- Critical/High severity count

### Filters

#### 🎯 Priority Vulnerability Filters (Click to activate)
1. **Storage Layout Issues** - Upgrade storage problems
2. **Proxy Logic Misalignment** - Proxy/implementation bugs
3. **Access Control Bypass** - Authorization issues
4. **Edge-Case Insolvency** - Withdrawal race conditions
5. **Precision Loss** - Math/rounding errors
6. **Stale Price Oracle** - Price manipulation
7. **Batched Deposit Queue** - Queue manipulation
8. **Vault Initialization Race** - Init race conditions
9. **Token Loss Cross-Chain** - Bridge token loss

#### 📊 Severity Filters (Pre-selected: High + Medium)
- Critical
- High ✓
- Medium ✓
- Low

### Search Box
Type to search:
- Contract names: "AsyncVault", "Hub", "Gateway"
- Function names: "withdraw", "initialize", "deposit"
- Keywords: "reentrancy", "overflow", "access control"

## How to Use

### Scenario 1: Find All Storage Issues
1. Click "Storage Layout Issues" chip
2. Threats list shows only storage-related issues
3. Highlighted in red border

### Scenario 2: Review High-Severity Access Control
1. Uncheck "Medium" and "Low" severity
2. Click "Access Control Bypass" priority filter
3. See only critical access control issues

### Scenario 3: Audit Specific Contract
1. Type contract name in search (e.g., "AsyncVault")
2. Apply priority filters as needed
3. Review all AsyncVault-related threats

### Scenario 4: Export for Reporting
1. Apply your filters
2. Click "Export Filtered Results"
3. Save JSON file
4. Share with team or import to other tools

## What's Automatically Filtered Out

✅ **You won't see:**
- Previous audit findings
- Hub/BalanceSheet manager trust issues
- Known griefing on Hub.createPool
- Arbitrage issues (solved)
- Cross-chain timing issues (except token loss!)
- GasService problems
- Theoretical issues without PoC
- Fee-on-transfer/ERC777/rebasing token issues

## Color Coding

- 🔴 **Red border (thick)** = Priority vulnerability match
- 🟠 **Orange border** = High severity
- 🟡 **Yellow border** = Medium severity
- 🟢 **Green border** = Low severity
- 🏷️ **Red badges** = Priority type (e.g., "🎯 Access Control Bypass")

## Tips

1. **Start broad, then narrow** - Begin with severity filters, then add priority filters
2. **Use search for targeted review** - Know what you're looking for? Search directly
3. **Reset often** - Click "Reset All Filters" to start fresh
4. **Export regularly** - Save filtered results as you go
5. **Look for red badges** - These are your priority vulnerabilities

## Files in This Directory

| File | Purpose |
|------|---------|
| `viewer-filtered.html` | ⭐ **Main tool - open this!** |
| `threat-model.json` | Raw data (748 threats) |
| `scope-config.json` | Filter configuration |
| `viewer.html` | Original viewer (unfiltered) |
| `filter_threats.py` | Python script (optional, needs Python) |
| `README.md` | Full documentation |
| `QUICK_START.md` | This file |

## Next Steps

1. **Open `viewer-filtered.html`** now
2. Click a few priority filters
3. Use search to find specific contracts
4. Export results when ready

## Need Help?

- Check `README.md` for detailed docs
- Review `scope-config.json` to see what's filtered
- Compare with `viewer.html` (unfiltered) to see the difference

---

**Last chance to procrastinate is over - open the viewer! 🚀**
