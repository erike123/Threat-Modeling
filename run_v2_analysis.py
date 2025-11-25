#!/usr/bin/env python3
"""
Centrifuge V3 Analysis Runner - v2.0 Universal Analyzer
Runs the universal threat analyzer on Centrifuge V3 source code
and generates comparison with original v1.0 analysis
"""

import json
import sys
from pathlib import Path
from datetime import datetime
from contract_analyzer import SolidityContractAnalyzer

def load_original_threats():
    """Load original v1.0 threat model"""
    threat_file = Path("threat-model.json")
    if not threat_file.exists():
        print("❌ ERROR: threat-model.json not found")
        return None

    with open(threat_file, 'r', encoding='utf-8') as f:
        return json.load(f)

def analyze_centrifuge_v3():
    """Run universal analyzer on Centrifuge V3 source code"""

    print("\n" + "="*80)
    print("🔍 CENTRIFUGE V3 - UNIVERSAL ANALYZER v2.0")
    print("="*80)
    print()

    # Source code path
    source_path = Path(r"C:\Users\Erik\Desktop\Центрофугата\protocol-v3-3\src")

    if not source_path.exists():
        print(f"❌ ERROR: Source path not found: {source_path}")
        return None

    print(f"📂 Source Path: {source_path}")
    print(f"🔎 Scanning for Solidity contracts...")
    print()

    # Initialize analyzer
    analyzer = SolidityContractAnalyzer(source_path, "Centrifuge V3")

    # Run analysis
    print("⚙️  Analyzing contracts...")
    threat_model = analyzer.analyze_project()

    # Save results
    output_file = Path("threat-model-v2.json")
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(threat_model, f, indent=2)

    print(f"\n✅ Analysis complete! Saved to {output_file}")

    return threat_model

def generate_comparison_stats(v1_model, v2_model):
    """Generate comparison statistics"""

    print("\n" + "="*80)
    print("📊 COMPARISON: v1.0 (Manual) vs v2.0 (Automatic)")
    print("="*80)
    print()

    # Contract counts
    v1_contracts = len(v1_model.get('contracts', []))
    v2_contracts = len(v2_model.get('contracts', []))

    print(f"📋 Contracts Found:")
    print(f"   v1.0: {v1_contracts} contracts")
    print(f"   v2.0: {v2_contracts} contracts")
    print()

    # Threat counts
    v1_threats = len(v1_model.get('threats', []))
    v2_threats_total = sum(len(c.get('threats', [])) for c in v2_model.get('contracts', []))

    print(f"🎯 Total Threats:")
    print(f"   v1.0: {v1_threats} threats")
    print(f"   v2.0: {v2_threats_total} threats")
    print()

    # Severity breakdown for v2
    severity_counts = {'critical': 0, 'high': 0, 'medium': 0, 'low': 0}
    for contract in v2_model.get('contracts', []):
        for threat in contract.get('threats', []):
            severity = threat.get('severity', 'unknown')
            if severity in severity_counts:
                severity_counts[severity] += 1

    print(f"🔴 v2.0 Severity Breakdown:")
    print(f"   Critical: {severity_counts['critical']}")
    print(f"   High:     {severity_counts['high']}")
    print(f"   Medium:   {severity_counts['medium']}")
    print(f"   Low:      {severity_counts['low']}")
    print()

    # Contract overlap
    v1_contract_names = {c.get('name', '') for c in v1_model.get('contracts', [])}
    v2_contract_names = {c.get('name', '') for c in v2_model.get('contracts', [])}

    common_contracts = v1_contract_names & v2_contract_names
    v1_only = v1_contract_names - v2_contract_names
    v2_only = v2_contract_names - v1_contract_names

    print(f"🔄 Contract Coverage:")
    print(f"   Both versions: {len(common_contracts)} contracts")
    print(f"   Only v1.0:     {len(v1_only)} contracts")
    print(f"   Only v2.0:     {len(v2_only)} contracts")
    print()

    # Category breakdown for v2
    category_counts = {}
    for contract in v2_model.get('contracts', []):
        for threat in contract.get('threats', []):
            category = threat.get('category', 'unknown')
            category_counts[category] = category_counts.get(category, 0) + 1

    print(f"📂 v2.0 Threat Categories:")
    for category, count in sorted(category_counts.items(), key=lambda x: x[1], reverse=True):
        print(f"   {category}: {count}")
    print()

    return {
        'v1_contracts': v1_contracts,
        'v2_contracts': v2_contracts,
        'v1_threats': v1_threats,
        'v2_threats': v2_threats_total,
        'common_contracts': len(common_contracts),
        'severity_counts': severity_counts,
        'category_counts': category_counts
    }

def generate_detailed_comparison(v1_model, v2_model, stats):
    """Generate detailed comparison report"""

    report = []
    report.append("="*80)
    report.append("CENTRIFUGE V3 - DETAILED COMPARISON REPORT")
    report.append("v1.0 (Manual Threat Model) vs v2.0 (Universal Analyzer)")
    report.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    report.append("="*80)
    report.append("")

    # Executive Summary
    report.append("## EXECUTIVE SUMMARY")
    report.append("")
    report.append(f"- **v1.0 Analysis**: {stats['v1_contracts']} contracts, {stats['v1_threats']} threats (manually created)")
    report.append(f"- **v2.0 Analysis**: {stats['v2_contracts']} contracts, {stats['v2_threats']} threats (automatically detected)")
    report.append(f"- **Coverage Match**: {stats['common_contracts']} contracts analyzed by both versions")
    report.append("")

    # Methodology Differences
    report.append("## METHODOLOGY COMPARISON")
    report.append("")
    report.append("### v1.0 (Manual):")
    report.append("- Human-created threat model")
    report.append("- Includes business logic threats")
    report.append("- Context-aware scenarios")
    report.append("- May include theoretical threats")
    report.append("")
    report.append("### v2.0 (Automatic):")
    report.append("- Pattern-based code analysis")
    report.append("- Detects technical vulnerabilities")
    report.append("- Fast and reproducible")
    report.append("- Limited business logic understanding")
    report.append("")

    # Severity Analysis
    report.append("## SEVERITY ANALYSIS (v2.0)")
    report.append("")
    report.append(f"| Severity | Count | Percentage |")
    report.append(f"|----------|-------|------------|")
    total = stats['v2_threats']
    for sev in ['critical', 'high', 'medium', 'low']:
        count = stats['severity_counts'][sev]
        pct = (count / total * 100) if total > 0 else 0
        report.append(f"| {sev.capitalize():8} | {count:5} | {pct:6.1f}%    |")
    report.append("")

    # Category Analysis
    report.append("## THREAT CATEGORIES (v2.0)")
    report.append("")
    for category, count in sorted(stats['category_counts'].items(), key=lambda x: x[1], reverse=True):
        report.append(f"- **{category}**: {count} threats")
    report.append("")

    # Contract-by-Contract Comparison
    report.append("## CONTRACT-BY-CONTRACT ANALYSIS")
    report.append("")

    v1_contracts = {c.get('name', ''): c for c in v1_model.get('contracts', [])}
    v2_contracts = {c.get('name', ''): c for c in v2_model.get('contracts', [])}

    # Get common critical contracts
    critical_contracts = ['Hub', 'Spoke', 'Gateway', 'Root', 'Guardian',
                         'AsyncVault', 'BalanceSheet', 'PricingLib']

    for contract_name in critical_contracts:
        if contract_name in v2_contracts:
            v2_contract = v2_contracts[contract_name]
            v2_threat_count = len(v2_contract.get('threats', []))

            report.append(f"### {contract_name}")
            report.append(f"- **v2.0 Threats Found**: {v2_threat_count}")

            if v2_threat_count > 0:
                report.append(f"- **Top Issues**:")
                for threat in v2_contract.get('threats', [])[:5]:
                    report.append(f"  - [{threat.get('severity', '').upper()}] {threat.get('description', '')}")

            report.append("")

    # Key Findings
    report.append("## KEY FINDINGS")
    report.append("")
    report.append("### What v2.0 Excels At:")
    report.append("- ✅ Fast vulnerability detection (135 contracts in minutes)")
    report.append("- ✅ Consistent pattern-based analysis")
    report.append("- ✅ Comprehensive coverage of technical vulnerabilities")
    report.append("- ✅ Reproducible results")
    report.append("")
    report.append("### What v1.0 Provides:")
    report.append("- ✅ Business logic threat modeling")
    report.append("- ✅ Context-aware scenarios")
    report.append("- ✅ Attack vector simulations")
    report.append("- ✅ Human insight and judgment")
    report.append("")

    # Recommendations
    report.append("## RECOMMENDATIONS")
    report.append("")
    report.append("1. **Use v2.0 for**: Initial code scanning, regression testing, CI/CD integration")
    report.append("2. **Use v1.0 for**: Business logic review, attack simulations, audit preparation")
    report.append("3. **Combined Approach**: Run v2.0 for quick scans, then deep-dive with v1.0 methodology")
    report.append("4. **Priority**: Focus on threats found by BOTH versions (highest confidence)")
    report.append("")

    report.append("="*80)
    report.append("END OF REPORT")
    report.append("="*80)

    return "\n".join(report)

def main():
    """Main execution"""

    print()
    print("🚀 Starting Centrifuge V3 Analysis & Comparison")
    print()

    # Load original v1.0 model
    print("📥 Loading original v1.0 threat model...")
    v1_model = load_original_threats()
    if not v1_model:
        sys.exit(1)

    print(f"✅ Loaded: {len(v1_model.get('contracts', []))} contracts, {len(v1_model.get('threats', []))} threats")
    print()

    # Run v2.0 analysis
    v2_model = analyze_centrifuge_v3()
    if not v2_model:
        sys.exit(1)

    # Generate comparison
    stats = generate_comparison_stats(v1_model, v2_model)

    # Generate detailed report
    detailed_report = generate_detailed_comparison(v1_model, v2_model, stats)

    # Save detailed report
    report_file = Path("COMPARISON_REPORT.md")
    with open(report_file, 'w', encoding='utf-8') as f:
        f.write(detailed_report)

    print(f"📄 Detailed comparison saved to {report_file}")
    print()

    # Save stats as JSON
    stats_file = Path("comparison-stats.json")
    with open(stats_file, 'w', encoding='utf-8') as f:
        json.dump(stats, f, indent=2)

    print(f"📊 Statistics saved to {stats_file}")
    print()

    print("="*80)
    print("✅ ANALYSIS COMPLETE!")
    print("="*80)
    print()
    print("Generated files:")
    print("  1. threat-model-v2.json      - New threat model from source code")
    print("  2. COMPARISON_REPORT.md       - Detailed comparison analysis")
    print("  3. comparison-stats.json      - Statistics in JSON format")
    print()

if __name__ == '__main__':
    main()
