#!/usr/bin/env python3
"""
Centrifuge V3 Threat Model Filter
Filters threat model JSON to focus on in-scope priority vulnerabilities
"""

import json
import re
from datetime import datetime
from typing import Dict, List, Set

# Priority vulnerability definitions
PRIORITY_VULNERABILITIES = {
    'storage': {
        'name': 'Storage Layout Issues',
        'keywords': ['storage', 'upgrade', 'proxy', 'layout', 'collision', 'slot'],
        'contracts': ['Upgradeable', 'Proxy'],
        'functions': []
    },
    'proxy': {
        'name': 'Proxy Logic Misalignment',
        'keywords': ['proxy', 'implementation', 'delegatecall', 'initialize', 'selector'],
        'contracts': ['Proxy', 'Hub', 'Spoke'],
        'functions': []
    },
    'access': {
        'name': 'Access Control Bypass',
        'keywords': ['auth', 'access control', 'onlyOwner', 'privileged', 'factory', 'bypass', 'authorization'],
        'contracts': ['Factory', 'Root', 'Auth', 'Guardian'],
        'functions': ['auth', 'rely', 'deny', 'ward']
    },
    'insolvency': {
        'name': 'Edge-Case Insolvency',
        'keywords': ['insolvency', 'withdrawal', 'redeem', 'liquidity', 'race', 'frontrun'],
        'contracts': ['AsyncVault', 'Vault', 'Manager', 'BalanceSheet', 'Escrow'],
        'functions': ['withdraw', 'redeem', 'requestRedeem']
    },
    'precision': {
        'name': 'Precision Loss',
        'keywords': ['precision', 'rounding', 'overflow', 'underflow', 'math', 'calculation'],
        'contracts': ['PricingLib', 'Valuation', 'Accounting', 'BalanceSheet'],
        'functions': []
    },
    'oracle': {
        'name': 'Stale Price Oracle',
        'keywords': ['oracle', 'price', 'stale', 'sandwich', 'manipulation', 'MEV'],
        'contracts': ['Valuation', 'PricingLib', 'BalanceSheet'],
        'functions': ['updateAccountingValue', 'pricePoolPerAsset', 'pricePoolPerShare']
    },
    'queue': {
        'name': 'Batched Deposit Queue Manipulation',
        'keywords': ['batch', 'queue', 'deposit', 'manipulation', 'DOS', 'griefing'],
        'contracts': ['AsyncVault', 'Manager', 'ShareClassManager'],
        'functions': ['requestDeposit', 'approveDeposits', 'claimDeposit']
    },
    'init': {
        'name': 'Vault Initialization Race',
        'keywords': ['initialize', 'init', 'constructor', 'race', 'frontrun', 'create'],
        'contracts': ['AsyncVault', 'Vault', 'Factory'],
        'functions': ['initialize', 'constructor', 'newVault', 'createPool']
    },
    'crosschain': {
        'name': 'Token Loss in Cross-Chain',
        'keywords': ['cross-chain', 'bridge', 'message', 'token loss', 'stuck', 'Gateway'],
        'contracts': ['Gateway', 'Adapter', 'MessageProcessor', 'Escrow'],
        'functions': ['send', 'receive', 'dispatch', 'execute']
    }
}

# Out of scope patterns
OUT_OF_SCOPE_PATTERNS = [
    r'griefing.*createPool',
    r'arbitrage',
    r'cross-chain.*(timing|order)',
    r'race.*condition.*message',
    r'GasService',
    r'subsidized.*spam',
    r'AsyncRequest.*_withdraw.*price',
    r'Root\.relySchedule.*timelock',
    r'fee-on-transfer',
    r'ERC777',
    r'rebasing',
    r'theoretical.*without.*PoC'
]


def match_priority_vulnerability(threat: Dict) -> List[Dict]:
    """
    Check if a threat matches any priority vulnerability criteria
    Returns list of matches with scores
    """
    matches = []

    threat_text = f"{threat.get('contract', '')} {threat.get('function', '')} " \
                  f"{threat.get('description', '')} {threat.get('category', '')}".lower()

    for vuln_type, vuln in PRIORITY_VULNERABILITIES.items():
        score = 0

        # Check keywords
        for keyword in vuln['keywords']:
            if keyword.lower() in threat_text:
                score += 2

        # Check contracts
        for contract_pattern in vuln['contracts']:
            if contract_pattern.lower() in threat.get('contract', '').lower():
                score += 3

        # Check functions
        for func_pattern in vuln['functions']:
            if func_pattern.lower() in threat.get('function', '').lower():
                score += 3

        if score > 0:
            matches.append({
                'type': vuln_type,
                'name': vuln['name'],
                'score': score
            })

    # Sort by score descending
    matches.sort(key=lambda x: x['score'], reverse=True)
    return matches


def is_out_of_scope(threat: Dict) -> bool:
    """Check if a threat matches any out-of-scope criteria"""
    threat_text = f"{threat.get('contract', '')} {threat.get('function', '')} " \
                  f"{threat.get('description', '')}"

    # Check patterns
    for pattern in OUT_OF_SCOPE_PATTERNS:
        if re.search(pattern, threat_text, re.IGNORECASE):
            return True

    # Check trusted components
    if threat.get('contract') in ['Hub', 'BalanceSheet']:
        if 'manager' in threat.get('description', '').lower():
            return True

    return False


def filter_threats(input_file: str = 'threat-model.json') -> Dict:
    """
    Load and filter threat model JSON
    """
    print(f"Loading threat model from {input_file}...")

    with open(input_file, 'r') as f:
        data = json.load(f)

    all_threats = []

    # Extract threats from contracts
    for contract in data.get('contracts', []):
        for threat in contract.get('threats', []):
            threat_copy = threat.copy()
            threat_copy['contract'] = contract['name']
            threat_copy['file'] = contract.get('file', 'unknown')
            all_threats.append(threat_copy)

    print(f"Total threats found: {len(all_threats)}")

    # Filter and categorize
    in_scope_threats = []
    out_of_scope_threats = []
    priority_threats = []

    for threat in all_threats:
        if is_out_of_scope(threat):
            out_of_scope_threats.append(threat)
            continue

        priority_matches = match_priority_vulnerability(threat)
        threat['priority_matches'] = priority_matches
        threat['is_priority'] = len(priority_matches) > 0

        in_scope_threats.append(threat)

        if threat['is_priority']:
            priority_threats.append(threat)

    print(f"In-scope threats: {len(in_scope_threats)}")
    print(f"Out-of-scope threats: {len(out_of_scope_threats)}")
    print(f"Priority vulnerability matches: {len(priority_threats)}")

    # Categorize by vulnerability type
    by_category = {}
    for threat in priority_threats:
        for match in threat['priority_matches']:
            vuln_type = match['type']
            if vuln_type not in by_category:
                by_category[vuln_type] = []
            by_category[vuln_type].append(threat)

    return {
        'metadata': {
            'generated_at': datetime.now().isoformat(),
            'total_threats': len(all_threats),
            'in_scope': len(in_scope_threats),
            'out_of_scope': len(out_of_scope_threats),
            'priority_matches': len(priority_threats)
        },
        'priority_vulnerabilities': by_category,
        'all_in_scope_threats': in_scope_threats,
        'out_of_scope_threats': out_of_scope_threats
    }


def generate_markdown_report(filtered_data: Dict, output_file: str = 'FILTERED_THREATS.md'):
    """Generate a markdown report of filtered threats"""

    md = []
    md.append("# Centrifuge V3 - Filtered Threat Analysis Report\n")
    md.append(f"**Generated:** {filtered_data['metadata']['generated_at']}\n")
    md.append("---\n")

    md.append("## Executive Summary\n")
    md.append(f"- **Total Threats Analyzed:** {filtered_data['metadata']['total_threats']}")
    md.append(f"- **In-Scope Threats:** {filtered_data['metadata']['in_scope']}")
    md.append(f"- **Out-of-Scope (Filtered):** {filtered_data['metadata']['out_of_scope']}")
    md.append(f"- **Priority Vulnerability Matches:** {filtered_data['metadata']['priority_matches']}\n")

    md.append("## Out of Scope\n")
    md.append("The following items are excluded from this analysis:\n")
    md.append("- Everything from previous V3 audits")
    md.append("- Hub and Balance Sheet Manager trust issues")
    md.append("- Griefing on Hub.createPool")
    md.append("- Arbitrage issues between assets")
    md.append("- Cross-chain message timing/ordering (except token loss)")
    md.append("- GasService estimation issues")
    md.append("- Subsidized fund spam")
    md.append("- AsyncRequest withdrawal price timing")
    md.append("- Root.relySchedule timelock bypass")
    md.append("- Fee-on-transfer/ERC777/rebasing tokens")
    md.append("- Theoretical issues without PoC\n")

    md.append("---\n")
    md.append("## Priority Vulnerabilities\n")

    for vuln_type, vuln_config in PRIORITY_VULNERABILITIES.items():
        threats = filtered_data['priority_vulnerabilities'].get(vuln_type, [])

        md.append(f"\n### {vuln_config['name']} ({len(threats)} findings)\n")

        if threats:
            md.append("| Contract | Function | Severity | Description |")
            md.append("|----------|----------|----------|-------------|")

            for threat in threats[:20]:  # Limit to top 20 per category
                contract = threat.get('contract', 'Unknown')
                function = threat.get('function', 'general')
                severity = threat.get('severity', 'unknown').upper()
                desc = threat.get('description', 'No description')[:100]

                md.append(f"| {contract} | {function} | {severity} | {desc} |")

            if len(threats) > 20:
                md.append(f"\n*...and {len(threats) - 20} more*\n")
        else:
            md.append("*No threats found matching this category*\n")

    md.append("\n---\n")
    md.append("## High/Critical Severity In-Scope Threats\n")

    high_severity = [
        t for t in filtered_data['all_in_scope_threats']
        if t.get('severity') in ['critical', 'high']
    ]

    md.append(f"Total: {len(high_severity)}\n")

    if high_severity:
        md.append("| Contract | Function | Severity | Category | Description |")
        md.append("|----------|----------|----------|----------|-------------|")

        for threat in high_severity[:50]:  # Top 50
            contract = threat.get('contract', 'Unknown')
            function = threat.get('function', 'general')
            severity = threat.get('severity', 'unknown').upper()
            category = threat.get('category', 'Unknown')
            desc = threat.get('description', 'No description')[:80]

            md.append(f"| {contract} | {function} | {severity} | {category} | {desc} |")

        if len(high_severity) > 50:
            md.append(f"\n*...and {len(high_severity) - 50} more*\n")

    report_text = '\n'.join(md)

    with open(output_file, 'w') as f:
        f.write(report_text)

    print(f"\nMarkdown report saved to: {output_file}")
    return report_text


def main():
    """Main execution"""
    print("=" * 60)
    print("Centrifuge V3 Threat Model Filter")
    print("=" * 60)

    # Filter threats
    filtered_data = filter_threats('threat-model.json')

    # Save filtered JSON
    output_json = 'filtered-threats.json'
    with open(output_json, 'w') as f:
        json.dump(filtered_data, f, indent=2)
    print(f"\nFiltered data saved to: {output_json}")

    # Generate markdown report
    generate_markdown_report(filtered_data, 'FILTERED_THREATS.md')

    # Print summary
    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)
    print(f"Total threats: {filtered_data['metadata']['total_threats']}")
    print(f"In-scope: {filtered_data['metadata']['in_scope']}")
    print(f"Priority matches: {filtered_data['metadata']['priority_matches']}")
    print("\nPriority breakdown:")
    for vuln_type, vuln_config in PRIORITY_VULNERABILITIES.items():
        count = len(filtered_data['priority_vulnerabilities'].get(vuln_type, []))
        print(f"  - {vuln_config['name']}: {count}")
    print("=" * 60)


if __name__ == '__main__':
    main()
