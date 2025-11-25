#!/usr/bin/env python3
"""
🔍 Security Diff Analyzer Module for Centrifuge Threat Modeling Tool
Integrates git diff analysis with threat modeling workflow
Version 1.0 - Integrated Module
"""

import subprocess
import re
import json
import os
from datetime import datetime
from typing import List, Dict, Tuple, Optional
from collections import defaultdict
from pathlib import Path

class Colors:
    """Terminal color codes"""
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'

class SecurityDiffAnalyzer:
    """Analyzes security implications of code changes"""

    # Security-relevant patterns to search for
    SECURITY_PATTERNS = {
        'authentication': [
            r'auth\b', r'onlyAuth', r'require.*auth', r'modifier\s+auth',
            r'isAuthorized', r'checkAuth', r'AccessControl'
        ],
        'access_control': [
            r'onlyOwner', r'onlyAdmin', r'require.*owner', r'require.*admin',
            r'permissions?', r'roles?', r'access'
        ],
        'arithmetic': [
            r'unchecked\s*\{', r'overflow', r'underflow',
            r'\+\+', r'--', r'\+=', r'-=', r'\*=', r'/='
        ],
        'reentrancy': [
            r'nonReentrant', r'reentrancyGuard', r'ReentrancyProtection',
            r'\.call\{', r'\.delegatecall', r'transfer\(', r'send\('
        ],
        'input_validation': [
            r'require\(', r'assert\(', r'revert', r'if\s*\(.*\)\s*revert',
            r'bounds?', r'validate', r'check'
        ],
        'cryptography': [
            r'ecrecover', r'keccak256', r'sha256', r'signature',
            r'verify', r'hash', r'sign'
        ],
        'money_flow': [
            r'transfer', r'transferFrom', r'mint', r'burn',
            r'deposit', r'withdraw', r'redeem', r'claim'
        ],
        'upgrades': [
            r'initialize', r'upgrade', r'proxy', r'implementation',
            r'delegatecall'
        ],
        'oracle_pricing': [
            r'price', r'oracle', r'feed', r'NAV', r'valuation',
            r'exchange.*rate'
        ],
        'batch_operations': [
            r'batch', r'multicall', r'multiple', r'loop.*transfer'
        ]
    }

    # Critical vulnerability keywords
    CRITICAL_KEYWORDS = [
        'vulnerability', 'exploit', 'attack', 'malicious',
        'security', 'critical', 'emergency', 'pause'
    ]

    def __init__(self, repo_path: str, old_ref: str = 'HEAD~100', new_ref: str = 'HEAD'):
        """Initialize analyzer with git references"""
        self.repo_path = Path(repo_path)
        self.old_ref = old_ref
        self.new_ref = new_ref
        self.findings = defaultdict(list)

        # Validate repo path
        if not self.repo_path.exists():
            raise ValueError(f"Repository path does not exist: {repo_path}")

        git_dir = self.repo_path / ".git"
        if not git_dir.exists():
            raise ValueError(f"Not a git repository: {repo_path}")

    def run_git_command(self, cmd: List[str]) -> str:
        """Run a git command and return output"""
        try:
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                check=True,
                encoding='utf-8',
                errors='ignore',
                cwd=str(self.repo_path)
            )
            return result.stdout
        except subprocess.CalledProcessError as e:
            print(f"{Colors.RED}Error running git command: {e}{Colors.ENDC}")
            return ""

    def get_changed_files(self) -> List[str]:
        """Get list of changed Solidity files"""
        output = self.run_git_command([
            'git', 'diff', '--name-only',
            self.old_ref, self.new_ref
        ])
        files = [f for f in output.split('\n') if f.endswith('.sol')]
        return files

    def get_file_diff(self, file_path: str) -> str:
        """Get diff for a specific file"""
        return self.run_git_command([
            'git', 'diff', '-U5',
            self.old_ref, self.new_ref, '--', file_path
        ])

    def get_commits_in_range(self) -> List[Dict]:
        """Get commit messages and metadata in range"""
        output = self.run_git_command([
            'git', 'log',
            f'{self.old_ref}..{self.new_ref}',
            '--pretty=format:%H|%an|%ae|%ad|%s',
            '--date=short'
        ])

        commits = []
        for line in output.split('\n'):
            if line.strip():
                parts = line.split('|')
                if len(parts) >= 5:
                    commits.append({
                        'hash': parts[0],
                        'author': parts[1],
                        'email': parts[2],
                        'date': parts[3],
                        'message': '|'.join(parts[4:])
                    })
        return commits

    def analyze_commit_messages(self, commits: List[Dict]) -> Dict:
        """Analyze commit messages for security keywords"""
        security_commits = []
        fix_commits = []

        for commit in commits:
            msg_lower = commit['message'].lower()

            # Check for critical keywords
            is_security = any(kw in msg_lower for kw in self.CRITICAL_KEYWORDS)
            is_fix = msg_lower.startswith('fix:') or 'fix' in msg_lower

            if is_security:
                security_commits.append(commit)
            if is_fix:
                fix_commits.append(commit)

        return {
            'security_related': security_commits,
            'fixes': fix_commits,
            'total': len(commits)
        }

    def analyze_diff_patterns(self, diff: str, file_path: str) -> Dict:
        """Analyze diff for security-relevant patterns"""
        findings = defaultdict(list)

        lines = diff.split('\n')
        for i, line in enumerate(lines):
            # Only analyze added or modified lines
            if not (line.startswith('+') and not line.startswith('+++')):
                continue

            clean_line = line[1:].strip()

            # Check each security pattern category
            for category, patterns in self.SECURITY_PATTERNS.items():
                for pattern in patterns:
                    if re.search(pattern, clean_line, re.IGNORECASE):
                        context = self._get_context(lines, i, 2)
                        findings[category].append({
                            'file': file_path,
                            'line': clean_line,
                            'context': context,
                            'pattern': pattern
                        })

        return findings

    def _get_context(self, lines: List[str], index: int, context_size: int) -> List[str]:
        """Get surrounding context for a line"""
        start = max(0, index - context_size)
        end = min(len(lines), index + context_size + 1)
        return lines[start:end]

    def detect_new_external_calls(self, diff: str, file_path: str) -> List[Dict]:
        """Detect new external calls that could be security-relevant"""
        external_calls = []

        # Pattern for external calls
        call_patterns = [
            r'\+.*\.call\{',
            r'\+.*\.delegatecall\(',
            r'\+.*\.transfer\(',
            r'\+.*\.send\(',
            r'\+.*external.*returns'
        ]

        for line in diff.split('\n'):
            for pattern in call_patterns:
                if re.search(pattern, line):
                    external_calls.append({
                        'file': file_path,
                        'line': line.strip(),
                        'type': 'external_call'
                    })

        return external_calls

    def detect_removed_checks(self, diff: str, file_path: str) -> List[Dict]:
        """Detect removed require/assert statements"""
        removed_checks = []

        check_patterns = [
            r'^\-\s*require\(',
            r'^\-\s*assert\(',
            r'^\-\s*if\s*\(.*\)\s*revert'
        ]

        for line in diff.split('\n'):
            for pattern in check_patterns:
                if re.search(pattern, line):
                    removed_checks.append({
                        'file': file_path,
                        'line': line.strip(),
                        'type': 'removed_check',
                        'severity': 'HIGH'
                    })

        return removed_checks

    def detect_access_control_changes(self, diff: str, file_path: str) -> List[Dict]:
        """Detect changes to access control modifiers"""
        ac_changes = []

        modifier_pattern = r'(function\s+\w+.*?)(public|external|internal|private)'

        lines = diff.split('\n')
        for i, line in enumerate(lines):
            if line.startswith('-') or line.startswith('+'):
                match = re.search(modifier_pattern, line)
                if match:
                    # Check if visibility changed
                    if i + 1 < len(lines):
                        next_line = lines[i + 1]
                        if (line.startswith('-') and next_line.startswith('+')) or \
                           (line.startswith('+') and i > 0 and lines[i-1].startswith('-')):
                            ac_changes.append({
                                'file': file_path,
                                'old_line': line.strip(),
                                'new_line': next_line.strip() if i + 1 < len(lines) else '',
                                'type': 'visibility_change'
                            })

        return ac_changes

    def generate_report(self) -> Dict:
        """Generate comprehensive security analysis report"""
        print(f"{Colors.CYAN}[*] Starting security diff analysis...{Colors.ENDC}")

        # Get commits
        commits = self.get_commits_in_range()
        commit_analysis = self.analyze_commit_messages(commits)

        print(f"{Colors.GREEN}[*] Found {len(commits)} commits in range{Colors.ENDC}")
        print(f"{Colors.YELLOW}[*] Security-related commits: {len(commit_analysis['security_related'])}{Colors.ENDC}")
        print(f"{Colors.YELLOW}[*] Fix commits: {len(commit_analysis['fixes'])}{Colors.ENDC}")

        # Get changed files
        changed_files = self.get_changed_files()
        print(f"{Colors.CYAN}[*] Analyzing {len(changed_files)} changed Solidity files...{Colors.ENDC}")

        # Analyze each file
        all_findings = defaultdict(list)
        all_external_calls = []
        all_removed_checks = []
        all_ac_changes = []

        for file_path in changed_files:
            print(f"{Colors.BLUE}[*] Analyzing {file_path}...{Colors.ENDC}")
            diff = self.get_file_diff(file_path)

            # Pattern analysis
            file_findings = self.analyze_diff_patterns(diff, file_path)
            for category, findings in file_findings.items():
                all_findings[category].extend(findings)

            # Specific security checks
            all_external_calls.extend(self.detect_new_external_calls(diff, file_path))
            all_removed_checks.extend(self.detect_removed_checks(diff, file_path))
            all_ac_changes.extend(self.detect_access_control_changes(diff, file_path))

        # Compile report
        report = {
            'metadata': {
                'analysis_date': datetime.now().isoformat(),
                'repo_path': str(self.repo_path),
                'old_ref': self.old_ref,
                'new_ref': self.new_ref,
                'commits_analyzed': len(commits),
                'files_changed': len(changed_files)
            },
            'commit_analysis': commit_analysis,
            'pattern_findings': dict(all_findings),
            'security_critical': {
                'new_external_calls': all_external_calls,
                'removed_checks': all_removed_checks,
                'access_control_changes': all_ac_changes
            },
            'changed_files': changed_files
        }

        return report

    def print_summary(self, report: Dict):
        """Print human-readable summary"""
        print("\n" + "="*80)
        print(f"{Colors.BOLD}SECURITY DIFF ANALYSIS REPORT{Colors.ENDC}")
        print("="*80)

        meta = report['metadata']
        print(f"\n{Colors.CYAN}Analysis Date:{Colors.ENDC} {meta['analysis_date']}")
        print(f"{Colors.CYAN}Repository:{Colors.ENDC} {meta['repo_path']}")
        print(f"{Colors.CYAN}Comparing:{Colors.ENDC} {meta['old_ref']} -> {meta['new_ref']}")
        print(f"{Colors.CYAN}Commits Analyzed:{Colors.ENDC} {meta['commits_analyzed']}")
        print(f"{Colors.CYAN}Files Changed:{Colors.ENDC} {meta['files_changed']}")

        # Commit analysis
        print("\n" + "-"*80)
        print(f"{Colors.YELLOW}COMMIT ANALYSIS{Colors.ENDC}")
        print("-"*80)
        ca = report['commit_analysis']
        print(f"Security-related commits: {Colors.RED}{len(ca['security_related'])}{Colors.ENDC}")
        print(f"Fix commits: {Colors.YELLOW}{len(ca['fixes'])}{Colors.ENDC}")

        if ca['security_related']:
            print(f"\n{Colors.BOLD}Key Security Commits:{Colors.ENDC}")
            for commit in ca['security_related'][:10]:
                print(f"  {Colors.GREEN}[{commit['date']}]{Colors.ENDC} {commit['hash'][:8]} - {commit['message']}")

        # Critical findings
        print("\n" + "-"*80)
        print(f"{Colors.RED}{Colors.BOLD}SECURITY CRITICAL FINDINGS{Colors.ENDC}")
        print("-"*80)

        crit = report['security_critical']
        print(f"\n{Colors.RED}New External Calls: {len(crit['new_external_calls'])}{Colors.ENDC}")
        if crit['new_external_calls']:
            for call in crit['new_external_calls'][:5]:
                print(f"  {Colors.YELLOW}File:{Colors.ENDC} {call['file']}")
                print(f"  {Colors.CYAN}Line:{Colors.ENDC} {call['line']}")
                print()

        print(f"\n{Colors.RED}Removed Checks (HIGH SEVERITY): {len(crit['removed_checks'])}{Colors.ENDC}")
        if crit['removed_checks']:
            for check in crit['removed_checks']:
                print(f"  {Colors.YELLOW}File:{Colors.ENDC} {check['file']}")
                print(f"  {Colors.CYAN}Line:{Colors.ENDC} {check['line']}")
                print()

        print(f"\n{Colors.YELLOW}Access Control Changes: {len(crit['access_control_changes'])}{Colors.ENDC}")
        if crit['access_control_changes']:
            for change in crit['access_control_changes'][:5]:
                print(f"  {Colors.YELLOW}File:{Colors.ENDC} {change['file']}")
                print(f"  {Colors.RED}Old:{Colors.ENDC} {change['old_line']}")
                print(f"  {Colors.GREEN}New:{Colors.ENDC} {change['new_line']}")
                print()

        # Pattern findings
        print("\n" + "-"*80)
        print(f"{Colors.BLUE}PATTERN-BASED FINDINGS{Colors.ENDC}")
        print("-"*80)

        findings = report['pattern_findings']
        for category, items in sorted(findings.items(), key=lambda x: len(x[1]), reverse=True):
            print(f"\n{Colors.BOLD}{category.upper()}:{Colors.ENDC} {Colors.CYAN}{len(items)}{Colors.ENDC} findings")
            if items:
                unique_files = set(item['file'] for item in items)
                print(f"  Affected files: {', '.join(sorted(unique_files)[:5])}")
                if len(unique_files) > 5:
                    print(f"  ... and {len(unique_files) - 5} more")

        print("\n" + "="*80)
        print(f"{Colors.GREEN}END OF REPORT{Colors.ENDC}")
        print("="*80 + "\n")

    def save_report(self, report: Dict, filename: str):
        """Save report as JSON"""
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(report, f, indent=2)
        print(f"{Colors.GREEN}[*] Report saved to {filename}{Colors.ENDC}")


def main():
    """Main entry point for standalone usage"""
    import argparse

    parser = argparse.ArgumentParser(
        description='Security Diff Analyzer for Centrifuge Protocol v3'
    )
    parser.add_argument(
        '--repo',
        required=True,
        help='Path to git repository'
    )
    parser.add_argument(
        '--old-ref',
        default='HEAD~100',
        help='Old git reference (default: HEAD~100)'
    )
    parser.add_argument(
        '--new-ref',
        default='HEAD',
        help='New git reference (default: HEAD)'
    )
    parser.add_argument(
        '--output',
        default='security_diff_report.json',
        help='Output file for JSON report'
    )
    parser.add_argument(
        '--commits-since',
        help='Analyze all commits since this date (YYYY-MM-DD)'
    )

    args = parser.parse_args()

    # Adjust old_ref if date specified
    old_ref = args.old_ref
    if args.commits_since:
        # Git will handle the date format
        old_ref = f'@{{"{args.commits_since}"}}'

    try:
        # Run analysis
        analyzer = SecurityDiffAnalyzer(args.repo, old_ref, args.new_ref)
        report = analyzer.generate_report()
        analyzer.print_summary(report)
        analyzer.save_report(report, args.output)
    except Exception as e:
        print(f"{Colors.RED}Error: {e}{Colors.ENDC}")
        return 1

    return 0


if __name__ == '__main__':
    exit(main())
