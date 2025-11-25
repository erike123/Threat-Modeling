#!/usr/bin/env python3
"""
Smart Contract Analyzer - Automatic Threat Model Generation
Analyzes Solidity contracts and generates comprehensive threat models
Works with ANY Web3 project
"""

import os
import re
import json
from pathlib import Path
from typing import Dict, List, Set, Tuple
from datetime import datetime

class SolidityContractAnalyzer:
    """Analyzes Solidity contracts and identifies potential threats"""

    def __init__(self, project_path: str, project_name: str = None):
        self.project_path = Path(project_path)
        self.project_name = project_name or self.project_path.name
        self.contracts = []
        self.total_threats = 0

    def analyze_project(self) -> Dict:
        """Main entry point - analyze entire project"""
        print(f"\n🔍 Analyzing project: {self.project_name}")
        print(f"📁 Path: {self.project_path}\n")

        # Find all Solidity files
        sol_files = self.find_solidity_files()
        print(f"Found {len(sol_files)} Solidity files\n")

        # Analyze each contract
        for sol_file in sol_files:
            print(f"  Analyzing: {sol_file.name}...")
            contract_data = self.analyze_contract(sol_file)
            if contract_data:
                self.contracts.append(contract_data)

        print(f"\n✅ Analysis complete!")
        print(f"   Contracts: {len(self.contracts)}")
        print(f"   Threats: {self.total_threats}")

        return self.generate_threat_model()

    def find_solidity_files(self) -> List[Path]:
        """Find all .sol files in project"""
        sol_files = []

        # Common Solidity directories
        search_dirs = [
            self.project_path / "contracts",
            self.project_path / "src",
            self.project_path / "contract",
            self.project_path,
        ]

        for search_dir in search_dirs:
            if search_dir.exists():
                sol_files.extend(search_dir.rglob("*.sol"))

        # Remove duplicates
        return list(set(sol_files))

    def analyze_contract(self, file_path: Path) -> Dict:
        """Analyze a single Solidity contract"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                source_code = f.read()

            # Extract contract info
            contract_name = self.extract_contract_name(source_code, file_path)
            if not contract_name:
                return None

            # Build contract data
            contract_data = {
                'name': contract_name,
                'file': str(file_path),
                'inherits': self.extract_inheritance(source_code),
                'stateVariables': self.extract_state_variables(source_code),
                'functions': self.extract_functions(source_code),
                'threats': []
            }

            # Detect threats
            threats = self.detect_threats(contract_data, source_code)
            contract_data['threats'] = threats
            self.total_threats += len(threats)

            return contract_data

        except Exception as e:
            print(f"    Error analyzing {file_path}: {e}")
            return None

    def extract_contract_name(self, source: str, file_path: Path) -> str:
        """Extract main contract name"""
        # Try contract definition
        match = re.search(r'contract\s+(\w+)', source)
        if match:
            return match.group(1)

        # Try interface
        match = re.search(r'interface\s+(\w+)', source)
        if match:
            return match.group(1)

        # Try library
        match = re.search(r'library\s+(\w+)', source)
        if match:
            return match.group(1)

        # Fallback to filename
        return file_path.stem

    def extract_inheritance(self, source: str) -> List[str]:
        """Extract inherited contracts"""
        inherits = []

        # Match: contract X is Y, Z
        matches = re.findall(r'contract\s+\w+\s+is\s+([\w,\s]+)', source)
        for match in matches:
            parents = [p.strip() for p in match.split(',')]
            inherits.extend(parents)

        return inherits

    def extract_state_variables(self, source: str) -> List[Dict]:
        """Extract state variables"""
        variables = []

        # Match state variable patterns
        patterns = [
            r'(public|private|internal)\s+(\w+)\s+(\w+)',
            r'(\w+)\s+(public|private|internal)\s+(\w+)',
            r'mapping\s*\([^)]+\)\s+(public|private|internal)\s+(\w+)',
        ]

        for pattern in patterns:
            matches = re.finditer(pattern, source)
            for match in matches:
                var_type = match.group(1) if 'mapping' not in match.group(0) else 'mapping'
                var_name = match.group(3) if len(match.groups()) >= 3 else match.group(2)

                variables.append({
                    'name': var_name,
                    'type': var_type,
                    'visibility': 'public',
                    'isMutable': 'constant' not in match.group(0).lower()
                })

        return variables

    def extract_functions(self, source: str) -> List[Dict]:
        """Extract contract functions"""
        functions = []

        # Match function definitions
        pattern = r'function\s+(\w+)\s*\([^)]*\)\s*(external|public|internal|private)?\s*(view|pure|payable)?\s*(returns\s*\([^)]*\))?'

        matches = re.finditer(pattern, source)
        for match in matches:
            func_name = match.group(1)
            visibility = match.group(2) or 'public'
            mutability = match.group(3) or 'nonpayable'

            # Get function body to check for external calls
            func_body = self.get_function_body(source, match.start())
            external_calls = self.detect_external_calls(func_body)

            functions.append({
                'name': func_name,
                'visibility': visibility,
                'stateMutability': mutability,
                'modifiers': self.extract_modifiers(func_body),
                'externalCalls': external_calls,
                'isPayable': 'payable' in mutability
            })

        return functions

    def get_function_body(self, source: str, start_pos: int) -> str:
        """Extract function body from source"""
        brace_count = 0
        in_body = False
        body = ""

        for i in range(start_pos, len(source)):
            char = source[i]

            if char == '{':
                brace_count += 1
                in_body = True

            if in_body:
                body += char

            if char == '}':
                brace_count -= 1
                if brace_count == 0 and in_body:
                    break

        return body

    def detect_external_calls(self, func_body: str) -> List[Dict]:
        """Detect external calls in function"""
        calls = []

        # Match .call, .delegatecall, .transfer, .send
        patterns = [
            r'\.call\s*\(',
            r'\.delegatecall\s*\(',
            r'\.transfer\s*\(',
            r'\.send\s*\(',
            r'(\w+)\s*\.\s*(\w+)\s*\(',
        ]

        for pattern in patterns:
            if re.search(pattern, func_body):
                calls.append({
                    'type': 'external',
                    'function': 'unknown'
                })

        return calls

    def extract_modifiers(self, func_body: str) -> List[str]:
        """Extract function modifiers"""
        modifiers = []

        # Common modifiers
        common_mods = ['onlyOwner', 'nonReentrant', 'whenNotPaused', 'auth', 'onlyRole']

        for mod in common_mods:
            if mod in func_body:
                modifiers.append(mod)

        return modifiers

    def detect_threats(self, contract: Dict, source: str) -> List[Dict]:
        """Detect potential threats in contract"""
        threats = []
        threat_id = 1

        # Check each detection method
        threats.extend(self.detect_reentrancy(contract, source, threat_id))
        threat_id += len(threats)

        threats.extend(self.detect_access_control(contract, source, threat_id))
        threat_id += len(threats)

        threats.extend(self.detect_oracle_issues(contract, source, threat_id))
        threat_id += len(threats)

        threats.extend(self.detect_upgrade_issues(contract, source, threat_id))
        threat_id += len(threats)

        threats.extend(self.detect_math_issues(contract, source, threat_id))
        threat_id += len(threats)

        threats.extend(self.detect_dos_issues(contract, source, threat_id))
        threat_id += len(threats)

        threats.extend(self.detect_privilege_issues(contract, source, threat_id))
        threat_id += len(threats)

        return threats

    def detect_reentrancy(self, contract: Dict, source: str, start_id: int) -> List[Dict]:
        """Detect reentrancy vulnerabilities"""
        threats = []

        for func in contract.get('functions', []):
            # Check if function has external calls without reentrancy guard
            has_external_calls = len(func.get('externalCalls', [])) > 0
            has_guard = 'nonReentrant' in func.get('modifiers', [])

            if has_external_calls and not has_guard:
                if func.get('visibility') in ['external', 'public']:
                    threats.append({
                        'id': f"{contract['name']}-{func['name']}-REEN-{start_id + len(threats)}",
                        'severity': 'critical',
                        'category': 'Denial of Service',
                        'function': func['name'],
                        'description': f"Function {func['name']} has external calls without reentrancy protection",
                        'mitigation': 'Add nonReentrant modifier or use checks-effects-interactions pattern'
                    })

        return threats

    def detect_access_control(self, contract: Dict, source: str, start_id: int) -> List[Dict]:
        """Detect missing access control"""
        threats = []

        # Check for state-changing functions without access control
        sensitive_keywords = ['transfer', 'withdraw', 'mint', 'burn', 'pause', 'upgrade', 'initialize']

        for func in contract.get('functions', []):
            func_name = func['name'].lower()
            has_modifier = len(func.get('modifiers', [])) > 0
            is_view = func.get('stateMutability') in ['view', 'pure']

            # Check if sensitive function without access control
            if any(keyword in func_name for keyword in sensitive_keywords):
                if not has_modifier and not is_view:
                    threats.append({
                        'id': f"{contract['name']}-{func['name']}-ACCESS-{start_id + len(threats)}",
                        'severity': 'high',
                        'category': 'Elevation of Privilege',
                        'function': func['name'],
                        'description': f"Sensitive function {func['name']} lacks access control",
                        'mitigation': 'Add access control modifier (onlyOwner, onlyRole, auth, etc.)'
                    })

        return threats

    def detect_oracle_issues(self, contract: Dict, source: str, start_id: int) -> List[Dict]:
        """Detect oracle-related vulnerabilities"""
        threats = []

        # Check for oracle usage
        oracle_patterns = [
            'getPrice', 'latestPrice', 'oracle', 'chainlink', 'priceFeed'
        ]

        if any(pattern in source.lower() for pattern in oracle_patterns):
            # Check for staleness validation
            if 'timestamp' not in source.lower() and 'updatedat' not in source.lower():
                threats.append({
                    'id': f"{contract['name']}-ORACLE-STALE-{start_id + len(threats)}",
                    'severity': 'high',
                    'category': 'Information Disclosure',
                    'function': 'oracle usage',
                    'description': 'Oracle price usage without staleness check',
                    'mitigation': 'Add timestamp validation and maximum age check for oracle data'
                })

            # Check for single source
            if source.count('getPrice') == 1:
                threats.append({
                    'id': f"{contract['name']}-ORACLE-SINGLE-{start_id + len(threats)}",
                    'severity': 'medium',
                    'category': 'Information Disclosure',
                    'function': 'oracle usage',
                    'description': 'Single oracle source without fallback',
                    'mitigation': 'Use multiple oracle sources or implement fallback mechanism'
                })

        return threats

    def detect_upgrade_issues(self, contract: Dict, source: str, start_id: int) -> List[Dict]:
        """Detect upgradeable contract issues"""
        threats = []

        # Check if upgradeable
        is_upgradeable = any([
            'Upgradeable' in inh for inh in contract.get('inherits', [])
        ]) or 'upgradeTo' in source

        if is_upgradeable:
            # Check for initialization issues
            if 'initialize' in source and 'initializer' not in source:
                threats.append({
                    'id': f"{contract['name']}-INIT-{start_id + len(threats)}",
                    'severity': 'critical',
                    'category': 'Elevation of Privilege',
                    'function': 'initialize',
                    'description': 'Initialize function without initializer modifier',
                    'mitigation': 'Add initializer modifier to prevent re-initialization'
                })

            # Check for storage layout issues
            threats.append({
                'id': f"{contract['name']}-STORAGE-{start_id + len(threats)}",
                'severity': 'high',
                'category': 'Tampering',
                'function': 'upgrade',
                'description': 'Upgradeable contract - verify storage layout compatibility',
                'mitigation': 'Use storage gap variables and validate layout before upgrades'
            })

        return threats

    def detect_math_issues(self, contract: Dict, source: str, start_id: int) -> List[Dict]:
        """Detect arithmetic issues"""
        threats = []

        # Check for unchecked blocks (Solidity 0.8+)
        if 'unchecked' in source:
            threats.append({
                'id': f"{contract['name']}-MATH-UNCHECKED-{start_id + len(threats)}",
                'severity': 'medium',
                'category': 'Tampering',
                'function': 'calculations',
                'description': 'Unchecked arithmetic blocks present',
                'mitigation': 'Verify arithmetic operations in unchecked blocks cannot overflow/underflow'
            })

        # Check for division operations
        if '/' in source:
            threats.append({
                'id': f"{contract['name']}-MATH-PRECISION-{start_id + len(threats)}",
                'severity': 'low',
                'category': 'Tampering',
                'function': 'calculations',
                'description': 'Division operations may have precision loss',
                'mitigation': 'Use higher precision and round in favor of protocol'
            })

        return threats

    def detect_dos_issues(self, contract: Dict, source: str, start_id: int) -> List[Dict]:
        """Detect denial of service vulnerabilities"""
        threats = []

        # Check for unbounded loops
        for_loops = re.findall(r'for\s*\([^)]+\)', source)
        while_loops = re.findall(r'while\s*\([^)]+\)', source)

        if len(for_loops) + len(while_loops) > 0:
            threats.append({
                'id': f"{contract['name']}-DOS-LOOP-{start_id + len(threats)}",
                'severity': 'medium',
                'category': 'Denial of Service',
                'function': 'loops',
                'description': 'Loops present - verify gas limits and bounded iterations',
                'mitigation': 'Ensure loops have bounded iterations and consider pagination'
            })

        # Check for array push in loops
        if 'push' in source and ('for' in source or 'while' in source):
            threats.append({
                'id': f"{contract['name']}-DOS-ARRAY-{start_id + len(threats)}",
                'severity': 'medium',
                'category': 'Denial of Service',
                'function': 'array operations',
                'description': 'Array modifications in loops may cause gas issues',
                'mitigation': 'Limit array sizes and avoid unbounded growth'
            })

        return threats

    def detect_privilege_issues(self, contract: Dict, source: str, start_id: int) -> List[Dict]:
        """Detect privilege escalation vectors"""
        threats = []

        # Check for role management
        if 'grantRole' in source or 'revokeRole' in source:
            threats.append({
                'id': f"{contract['name']}-PRIV-ROLE-{start_id + len(threats)}",
                'severity': 'high',
                'category': 'Elevation of Privilege',
                'function': 'role management',
                'description': 'Role management functions present - verify access control',
                'mitigation': 'Ensure only authorized addresses can grant/revoke roles'
            })

        # Check for ownership transfer
        if 'transferOwnership' in source:
            has_twostep = 'acceptOwnership' in source

            if not has_twostep:
                threats.append({
                    'id': f"{contract['name']}-PRIV-OWNER-{start_id + len(threats)}",
                    'severity': 'medium',
                    'category': 'Elevation of Privilege',
                    'function': 'transferOwnership',
                    'description': 'Ownership transfer without two-step process',
                    'mitigation': 'Implement two-step ownership transfer pattern'
                })

        return threats

    def generate_threat_model(self) -> Dict:
        """Generate complete threat model JSON"""
        return {
            'metadata': {
                'project': self.project_name,
                'generated_at': datetime.now().isoformat(),
                'tool': 'Smart Contract Threat Analyzer',
                'version': '1.0',
                'contracts_analyzed': len(self.contracts),
                'total_threats': self.total_threats
            },
            'contracts': self.contracts
        }


def main():
    """CLI entry point for standalone usage"""
    import sys

    if len(sys.argv) < 2:
        print("Usage: python contract_analyzer.py <project_path> [project_name]")
        print("\nExample:")
        print("  python contract_analyzer.py ./my-defi-project MyDeFi")
        print("  python contract_analyzer.py ./contracts")
        sys.exit(1)

    project_path = sys.argv[1]
    project_name = sys.argv[2] if len(sys.argv) > 2 else None

    # Analyze project
    analyzer = SolidityContractAnalyzer(project_path, project_name)
    threat_model = analyzer.analyze_project()

    # Save to JSON
    output_file = 'threat-model.json'
    with open(output_file, 'w') as f:
        json.dump(threat_model, f, indent=2)

    print(f"\n✅ Threat model saved to: {output_file}")
    print(f"\n📊 Summary:")
    print(f"   Project: {threat_model['metadata']['project']}")
    print(f"   Contracts: {threat_model['metadata']['contracts_analyzed']}")
    print(f"   Threats: {threat_model['metadata']['total_threats']}")


if __name__ == '__main__':
    main()
