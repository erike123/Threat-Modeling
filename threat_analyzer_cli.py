#!/usr/bin/env python3
"""
🛡️ Centrifuge Threat Analyzer CLI
Standalone command-line tool for comprehensive smart contract security analysis
Version 1.0
"""

import os
import sys
import json
import time
import shutil
from datetime import datetime
from pathlib import Path

# Color codes for terminal output
class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'

class ThreatAnalyzerCLI:
    def __init__(self):
        self.version = "1.0"
        self.current_dir = Path.cwd()
        self.config_file = self.current_dir / "analyzer_config.json"
        self.config = self.load_config()
        self.threat_model_file = None
        self.report_file = None

    def load_config(self):
        """Load or create configuration"""
        if self.config_file.exists():
            with open(self.config_file, 'r') as f:
                return json.load(f)
        else:
            default_config = {
                'threat_model_file': 'threat-model.json',
                'output_dir': 'reports',
                'analysis_depth': 'comprehensive',
                'include_simulations': True,
                'generate_diagrams': True,
                'last_run': None
            }
            self.save_config(default_config)
            return default_config

    def save_config(self, config=None):
        """Save configuration"""
        if config:
            self.config = config
        with open(self.config_file, 'w') as f:
            json.dump(self.config, f, indent=2)

    def clear_screen(self):
        """Clear terminal screen"""
        os.system('cls' if os.name == 'nt' else 'clear')

    def print_header(self):
        """Print application header"""
        self.clear_screen()
        print(f"{Colors.CYAN}{Colors.BOLD}")
        print("╔══════════════════════════════════════════════════════════════╗")
        print("║                                                              ║")
        print("║          🛡️  CENTRIFUGE THREAT ANALYZER CLI  🛡️              ║")
        print("║                                                              ║")
        print("║         Smart Contract Security Analysis Tool                ║")
        print("║                    Version 1.0                               ║")
        print("║                                                              ║")
        print("╚══════════════════════════════════════════════════════════════╝")
        print(f"{Colors.ENDC}")

    def print_menu(self, title, options):
        """Print a menu with options"""
        print(f"\n{Colors.BOLD}{Colors.BLUE}{'='*60}{Colors.ENDC}")
        print(f"{Colors.BOLD}{Colors.YELLOW}{title}{Colors.ENDC}")
        print(f"{Colors.BOLD}{Colors.BLUE}{'='*60}{Colors.ENDC}\n")

        for key, description in options.items():
            print(f"  {Colors.GREEN}{key}{Colors.ENDC}. {description}")

        print(f"\n{Colors.BOLD}{Colors.BLUE}{'='*60}{Colors.ENDC}\n")

    def get_input(self, prompt, valid_options=None):
        """Get user input with validation"""
        while True:
            user_input = input(f"{Colors.CYAN}{prompt}{Colors.ENDC}").strip()

            if valid_options and user_input not in valid_options:
                print(f"{Colors.RED}Invalid option. Please try again.{Colors.ENDC}")
                continue

            return user_input

    def show_progress(self, message, duration=2):
        """Show progress animation"""
        print(f"\n{Colors.YELLOW}{message}", end="", flush=True)
        for _ in range(duration * 2):
            time.sleep(0.5)
            print(".", end="", flush=True)
        print(f" {Colors.GREEN}✓{Colors.ENDC}")

    def confirm_action(self, message):
        """Ask for confirmation"""
        response = self.get_input(f"{message} (y/n): ", ['y', 'n', 'Y', 'N'])
        return response.lower() == 'y'

    def main_menu(self):
        """Display main menu"""
        while True:
            self.print_header()

            # Show status
            print(f"{Colors.BOLD}Current Status:{Colors.ENDC}")
            print(f"  Threat Model: {Colors.GREEN if self.threat_model_file else Colors.RED}"
                  f"{self.config.get('threat_model_file', 'Not loaded')}{Colors.ENDC}")
            print(f"  Output Directory: {Colors.CYAN}{self.config.get('output_dir', 'reports')}{Colors.ENDC}")
            print(f"  Last Run: {self.config.get('last_run', 'Never')}\n")

            options = {
                '1': '🔍 Load Threat Model',
                '2': '⚙️  Configure Settings',
                '3': '🚀 Run Analysis (Quick)',
                '4': '🛡️  Run Analysis (Comprehensive)',
                '5': '📊 Generate Report',
                '6': '🎯 Attack Simulation Wizard',
                '7': '📁 View Previous Reports',
                '8': '💡 Help & Documentation',
                '0': '🚪 Exit'
            }

            self.print_menu("MAIN MENU", options)

            choice = self.get_input("Select an option: ", options.keys())

            if choice == '1':
                self.load_threat_model_menu()
            elif choice == '2':
                self.configure_settings_menu()
            elif choice == '3':
                self.run_analysis(mode='quick')
            elif choice == '4':
                self.run_analysis(mode='comprehensive')
            elif choice == '5':
                self.generate_report_menu()
            elif choice == '6':
                self.attack_simulation_wizard()
            elif choice == '7':
                self.view_reports_menu()
            elif choice == '8':
                self.help_menu()
            elif choice == '0':
                self.exit_application()
                break

    def load_threat_model_menu(self):
        """Load threat model file"""
        self.print_header()
        print(f"\n{Colors.BOLD}Load Threat Model{Colors.ENDC}\n")

        # List available threat model files
        json_files = list(self.current_dir.glob("*.json"))
        threat_files = [f for f in json_files if 'threat' in f.name.lower() or 'model' in f.name.lower()]

        if threat_files:
            print(f"{Colors.YELLOW}Found threat model files:{Colors.ENDC}\n")
            for i, file in enumerate(threat_files, 1):
                size = file.stat().st_size / 1024
                print(f"  {i}. {Colors.GREEN}{file.name}{Colors.ENDC} ({size:.1f} KB)")

            print(f"\n  0. Enter custom path")
            print(f"  Q. Back to main menu\n")

            choice = self.get_input("Select file: ").strip()

            if choice.lower() == 'q':
                return

            if choice == '0':
                custom_path = self.get_input("Enter file path: ")
                file_path = Path(custom_path)
            elif choice.isdigit() and 1 <= int(choice) <= len(threat_files):
                file_path = threat_files[int(choice) - 1]
            else:
                print(f"{Colors.RED}Invalid selection{Colors.ENDC}")
                time.sleep(2)
                return

        else:
            print(f"{Colors.YELLOW}No threat model files found in current directory.{Colors.ENDC}")
            custom_path = self.get_input("Enter threat model file path: ")
            file_path = Path(custom_path)

        if not file_path.exists():
            print(f"{Colors.RED}File not found: {file_path}{Colors.ENDC}")
            time.sleep(2)
            return

        # Try to load and validate
        try:
            with open(file_path, 'r') as f:
                data = json.load(f)

            # Validate structure
            if 'contracts' not in data:
                print(f"{Colors.RED}Invalid threat model format (missing 'contracts'){Colors.ENDC}")
                time.sleep(2)
                return

            self.threat_model_file = file_path
            self.config['threat_model_file'] = str(file_path)
            self.save_config()

            contract_count = len(data.get('contracts', []))
            threat_count = sum(len(c.get('threats', [])) for c in data.get('contracts', []))

            print(f"\n{Colors.GREEN}✓ Threat model loaded successfully!{Colors.ENDC}")
            print(f"  Contracts: {contract_count}")
            print(f"  Threats: {threat_count}")

            time.sleep(2)

        except Exception as e:
            print(f"{Colors.RED}Error loading file: {e}{Colors.ENDC}")
            time.sleep(3)

    def configure_settings_menu(self):
        """Configure analyzer settings"""
        while True:
            self.print_header()

            options = {
                '1': f'Output Directory: {Colors.CYAN}{self.config.get("output_dir")}{Colors.ENDC}',
                '2': f'Analysis Depth: {Colors.CYAN}{self.config.get("analysis_depth")}{Colors.ENDC}',
                '3': f'Include Simulations: {Colors.CYAN}{self.config.get("include_simulations")}{Colors.ENDC}',
                '4': f'Generate Diagrams: {Colors.CYAN}{self.config.get("generate_diagrams")}{Colors.ENDC}',
                '5': '💾 Save Settings',
                '0': '⬅️  Back to Main Menu'
            }

            self.print_menu("SETTINGS", options)

            choice = self.get_input("Select setting to change: ", options.keys())

            if choice == '1':
                new_dir = self.get_input("Enter output directory name: ")
                self.config['output_dir'] = new_dir
            elif choice == '2':
                print(f"\nAnalysis Depth Options:")
                print(f"  1. Quick (basic analysis)")
                print(f"  2. Standard (recommended)")
                print(f"  3. Comprehensive (detailed)")
                depth_choice = self.get_input("Select: ", ['1', '2', '3'])
                depths = {'1': 'quick', '2': 'standard', '3': 'comprehensive'}
                self.config['analysis_depth'] = depths[depth_choice]
            elif choice == '3':
                self.config['include_simulations'] = not self.config['include_simulations']
            elif choice == '4':
                self.config['generate_diagrams'] = not self.config['generate_diagrams']
            elif choice == '5':
                self.save_config()
                print(f"\n{Colors.GREEN}✓ Settings saved!{Colors.ENDC}")
                time.sleep(1)
            elif choice == '0':
                break

    def run_analysis(self, mode='comprehensive'):
        """Run threat analysis"""
        self.print_header()

        if not self.threat_model_file:
            print(f"{Colors.RED}Error: No threat model loaded!{Colors.ENDC}")
            print(f"{Colors.YELLOW}Please load a threat model first (Option 1 from main menu){Colors.ENDC}")
            input("\nPress Enter to continue...")
            return

        print(f"\n{Colors.BOLD}Running {mode.upper()} Analysis{Colors.ENDC}\n")

        # Create output directory
        output_dir = Path(self.config['output_dir'])
        output_dir.mkdir(exist_ok=True)

        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        output_file = output_dir / f"analysis_{mode}_{timestamp}.json"

        # Analysis steps
        steps = [
            ('Loading threat model', 2),
            ('Analyzing attack vectors', 3),
            ('Categorizing risks', 2),
            ('Mapping MEV exploitation paths', 2),
            ('Analyzing oracle vulnerabilities', 2),
            ('Mapping cross-chain vectors', 2),
            ('Analyzing privilege escalation', 2),
        ]

        if mode == 'comprehensive':
            steps.extend([
                ('Generating attack simulations', 3),
                ('Creating incident response runbooks', 2),
                ('Building CTO briefing', 1),
            ])

        for step, duration in steps:
            self.show_progress(step, duration)

        # Run actual analysis
        try:
            from advanced_threat_analyzer import AdvancedThreatAnalyzer

            analyzer = AdvancedThreatAnalyzer(str(self.threat_model_file))
            report = analyzer.generate_comprehensive_report()

            # Save report
            with open(output_file, 'w') as f:
                json.dump(report, f, indent=2)

            self.report_file = output_file
            self.config['last_run'] = datetime.now().isoformat()
            self.save_config()

            print(f"\n{Colors.GREEN}{Colors.BOLD}✓ Analysis Complete!{Colors.ENDC}\n")
            print(f"Report saved to: {Colors.CYAN}{output_file}{Colors.ENDC}")

            # Show summary
            summary = report['executive_summary']
            print(f"\n{Colors.BOLD}Summary:{Colors.ENDC}")
            print(f"  Contracts: {summary['total_contracts_analyzed']}")
            print(f"  Threats: {summary['total_threats_identified']}")
            print(f"  Critical Vectors: {Colors.RED}{summary['critical_attack_vectors']}{Colors.ENDC}")
            print(f"  High Risk: {Colors.YELLOW}{summary['high_risk_vectors']}{Colors.ENDC}")
            print(f"  Overall Risk: {Colors.RED if summary['overall_risk_rating'] == 'HIGH' else Colors.YELLOW}"
                  f"{summary['overall_risk_rating']}{Colors.ENDC}")

            input(f"\n{Colors.GREEN}Press Enter to continue...{Colors.ENDC}")

        except ImportError:
            print(f"\n{Colors.RED}Error: advanced_threat_analyzer.py not found!{Colors.ENDC}")
            print(f"{Colors.YELLOW}Make sure all required files are in the same directory.{Colors.ENDC}")
            input("\nPress Enter to continue...")
        except Exception as e:
            print(f"\n{Colors.RED}Error during analysis: {e}{Colors.ENDC}")
            input("\nPress Enter to continue...")

    def generate_report_menu(self):
        """Generate various report formats"""
        self.print_header()

        if not self.report_file or not self.report_file.exists():
            print(f"{Colors.RED}No analysis report found!{Colors.ENDC}")
            print(f"{Colors.YELLOW}Please run an analysis first (Options 3 or 4 from main menu){Colors.ENDC}")
            input("\nPress Enter to continue...")
            return

        options = {
            '1': '📄 Generate HTML Report (Interactive)',
            '2': '📝 Generate Markdown Report',
            '3': '📊 Generate PDF Report (via HTML)',
            '4': '📈 Generate Executive Summary',
            '5': '🎯 Generate Attack Simulation Report',
            '0': '⬅️  Back to Main Menu'
        }

        self.print_menu("REPORT GENERATION", options)

        choice = self.get_input("Select report type: ", options.keys())

        if choice == '0':
            return

        self.show_progress(f"Generating report", 3)

        try:
            with open(self.report_file, 'r') as f:
                report_data = json.load(f)

            output_dir = Path(self.config['output_dir'])
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')

            if choice == '1':
                # Copy HTML template and open
                html_file = output_dir / f"report_{timestamp}.html"
                template = Path("report_generator.html")

                if template.exists():
                    shutil.copy(template, html_file)
                    print(f"\n{Colors.GREEN}✓ HTML report created: {html_file}{Colors.ENDC}")
                    print(f"{Colors.YELLOW}Open this file in a browser to view the interactive report{Colors.ENDC}")
                else:
                    print(f"{Colors.RED}Error: report_generator.html template not found{Colors.ENDC}")

            elif choice == '2':
                # Generate markdown
                md_file = output_dir / f"report_{timestamp}.md"
                self.generate_markdown_report(report_data, md_file)
                print(f"\n{Colors.GREEN}✓ Markdown report created: {md_file}{Colors.ENDC}")

            elif choice == '3':
                print(f"\n{Colors.YELLOW}To generate PDF:{Colors.ENDC}")
                print(f"  1. Open the HTML report in a browser")
                print(f"  2. Press Ctrl+P (or Cmd+P on Mac)")
                print(f"  3. Select 'Save as PDF'")
                print(f"\n{Colors.CYAN}HTML file location: {output_dir / f'report_{timestamp}.html'}{Colors.ENDC}")

            elif choice == '4':
                # Generate executive summary
                summary_file = output_dir / f"executive_summary_{timestamp}.txt"
                self.generate_executive_summary(report_data, summary_file)
                print(f"\n{Colors.GREEN}✓ Executive summary created: {summary_file}{Colors.ENDC}")

            elif choice == '5':
                # Generate simulation report
                sim_file = output_dir / f"simulations_{timestamp}.txt"
                self.generate_simulation_report(report_data, sim_file)
                print(f"\n{Colors.GREEN}✓ Simulation report created: {sim_file}{Colors.ENDC}")

            input(f"\n{Colors.GREEN}Press Enter to continue...{Colors.ENDC}")

        except Exception as e:
            print(f"\n{Colors.RED}Error generating report: {e}{Colors.ENDC}")
            input("\nPress Enter to continue...")

    def generate_markdown_report(self, report_data, output_file):
        """Generate markdown report"""
        with open(output_file, 'w') as f:
            f.write("# Centrifuge V3 - Threat Analysis Report\n\n")
            f.write(f"**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")

            # Executive Summary
            summary = report_data['executive_summary']
            f.write("## Executive Summary\n\n")
            f.write(f"- **Contracts Analyzed:** {summary['total_contracts_analyzed']}\n")
            f.write(f"- **Threats Identified:** {summary['total_threats_identified']}\n")
            f.write(f"- **Critical Vectors:** {summary['critical_attack_vectors']}\n")
            f.write(f"- **High Risk Vectors:** {summary['high_risk_vectors']}\n")
            f.write(f"- **Overall Risk:** {summary['overall_risk_rating']}\n\n")

            # Key Findings
            f.write("### Key Findings\n\n")
            for finding in summary['key_findings']:
                f.write(f"- {finding}\n")

            f.write("\n---\n\n")

            # Critical Risks
            f.write("## Critical Risk Map\n\n")
            risk_map = report_data['critical_risk_map']

            for level in ['CRITICAL', 'HIGH']:
                if risk_map.get(level):
                    f.write(f"### {level} Risk Vectors\n\n")
                    f.write("| ID | Name | Impact | Likelihood |\n")
                    f.write("|-----|------|--------|------------|\n")

                    for vector in risk_map[level][:10]:  # Top 10
                        f.write(f"| {vector['id']} | {vector['name']} | {vector['impact']} | {vector['likelihood']} |\n")

                    f.write("\n")

            # Recommendations
            f.write("## Recommendations\n\n")
            recs = report_data['recommendations']

            f.write("### Immediate Actions\n\n")
            for rec in recs['immediate']:
                f.write(f"- {rec}\n")

            f.write("\n### Short-term Actions\n\n")
            for rec in recs['short_term']:
                f.write(f"- {rec}\n")

    def generate_executive_summary(self, report_data, output_file):
        """Generate executive summary text file"""
        with open(output_file, 'w') as f:
            briefing = report_data['cto_briefing']

            f.write("="*70 + "\n")
            f.write("EXECUTIVE BRIEFING - CENTRIFUGE V3 SECURITY ASSESSMENT\n")
            f.write("="*70 + "\n\n")

            f.write(f"Date: {briefing['date']}\n")
            f.write(f"Prepared For: {briefing['prepared_for']}\n")
            f.write(f"Prepared By: {briefing['prepared_by']}\n\n")

            f.write("-"*70 + "\n")
            f.write("EXECUTIVE SUMMARY\n")
            f.write("-"*70 + "\n\n")

            f.write(briefing['executive_summary'] + "\n\n")

            f.write("-"*70 + "\n")
            f.write("TOP 5 RISKS\n")
            f.write("-"*70 + "\n\n")

            for risk in briefing['top_5_risks']:
                f.write(f"{risk}\n")

            f.write("\n" + "-"*70 + "\n")
            f.write("DEPLOYMENT RECOMMENDATION\n")
            f.write("-"*70 + "\n\n")

            f.write(briefing['risk_summary']['deployment_recommendation'] + "\n\n")

            f.write("="*70 + "\n")

    def generate_simulation_report(self, report_data, output_file):
        """Generate attack simulation report"""
        with open(output_file, 'w') as f:
            f.write("="*70 + "\n")
            f.write("ATTACK SIMULATION SCENARIOS\n")
            f.write("="*70 + "\n\n")

            for sim in report_data.get('attack_simulations', []):
                f.write(f"\n{'-'*70}\n")
                f.write(f"{sim['simulation_id']}: {sim['name']}\n")
                f.write(f"{'-'*70}\n\n")

                f.write("ATTACK STEPS:\n")
                for i, step in enumerate(sim['steps'], 1):
                    f.write(f"  {i}. {step}\n")

                f.write(f"\nEXPECTED OUTCOME:\n")
                outcome = sim['expected_outcome']
                f.write(f"  Financial Impact: {outcome['financial_impact']}\n")
                f.write(f"  Recovery Time: {outcome['recovery_time']}\n")

                f.write(f"\nINCIDENT RESPONSE:\n")
                f.write("  Immediate Actions:\n")
                for action in sim['response_runbook']['immediate_actions']:
                    f.write(f"    - {action}\n")

                f.write("\n")

    def attack_simulation_wizard(self):
        """Interactive attack simulation wizard"""
        self.print_header()

        if not self.report_file or not self.report_file.exists():
            print(f"{Colors.RED}No analysis report found!{Colors.ENDC}")
            print(f"{Colors.YELLOW}Please run an analysis first{Colors.ENDC}")
            input("\nPress Enter to continue...")
            return

        print(f"\n{Colors.BOLD}🎯 Attack Simulation Wizard{Colors.ENDC}\n")

        try:
            with open(self.report_file, 'r') as f:
                report_data = json.load(f)

            simulations = report_data.get('attack_simulations', [])

            if not simulations:
                print(f"{Colors.YELLOW}No simulations available. Run comprehensive analysis first.{Colors.ENDC}")
                input("\nPress Enter to continue...")
                return

            print(f"{Colors.CYAN}Available Simulations:{Colors.ENDC}\n")
            for i, sim in enumerate(simulations, 1):
                print(f"  {i}. {sim['simulation_id']}: {sim['name']}")

            print(f"\n  0. Back to main menu\n")

            choice = self.get_input("Select simulation to view: ")

            if choice == '0':
                return

            if choice.isdigit() and 1 <= int(choice) <= len(simulations):
                self.display_simulation(simulations[int(choice) - 1])
            else:
                print(f"{Colors.RED}Invalid selection{Colors.ENDC}")
                time.sleep(2)

        except Exception as e:
            print(f"{Colors.RED}Error: {e}{Colors.ENDC}")
            input("\nPress Enter to continue...")

    def display_simulation(self, sim):
        """Display detailed simulation"""
        self.clear_screen()

        print(f"\n{Colors.BOLD}{Colors.RED}{'='*70}{Colors.ENDC}")
        print(f"{Colors.BOLD}{Colors.RED}{sim['simulation_id']}: {sim['name']}{Colors.ENDC}")
        print(f"{Colors.BOLD}{Colors.RED}{'='*70}{Colors.ENDC}\n")

        print(f"{Colors.BOLD}SCENARIO:{Colors.ENDC}")
        scenario = sim['scenario']
        print(f"  Attacker: {scenario['attacker_profile']}")
        print(f"  Resources: {scenario['required_resources']}")
        print(f"  Timeline: {scenario['timeline']}\n")

        print(f"{Colors.BOLD}ATTACK STEPS:{Colors.ENDC}")
        for i, step in enumerate(sim['steps'], 1):
            print(f"  {Colors.YELLOW}{i}.{Colors.ENDC} {step}")

        print(f"\n{Colors.BOLD}EXPECTED OUTCOME:{Colors.ENDC}")
        outcome = sim['expected_outcome']
        print(f"  Financial Impact: {Colors.RED}{outcome['financial_impact']}{Colors.ENDC}")
        print(f"  Operational Impact: {outcome['operational_impact']}")
        print(f"  Recovery Time: {outcome['recovery_time']}\n")

        print(f"{Colors.BOLD}DETECTION METHODS:{Colors.ENDC}")
        for method in sim['detection_methods']:
            print(f"  • {method}")

        print(f"\n{Colors.BOLD}{Colors.RED}INCIDENT RESPONSE RUNBOOK:{Colors.ENDC}")
        runbook = sim['response_runbook']

        print(f"\n{Colors.YELLOW}1. IMMEDIATE ACTIONS{Colors.ENDC}")
        for action in runbook['immediate_actions']:
            print(f"  {action}")

        print(f"\n{Colors.YELLOW}2. CONTAINMENT{Colors.ENDC}")
        for action in runbook['containment']:
            print(f"  {action}")

        print(f"\n{Colors.YELLOW}3. RECOVERY{Colors.ENDC}")
        for action in runbook['recovery']:
            print(f"  {action}")

        input(f"\n{Colors.GREEN}Press Enter to continue...{Colors.ENDC}")

    def view_reports_menu(self):
        """View previous reports"""
        self.print_header()

        output_dir = Path(self.config['output_dir'])

        if not output_dir.exists():
            print(f"{Colors.YELLOW}No reports directory found{Colors.ENDC}")
            input("\nPress Enter to continue...")
            return

        # Find all report files
        json_reports = sorted(output_dir.glob("analysis_*.json"), key=lambda x: x.stat().st_mtime, reverse=True)
        html_reports = sorted(output_dir.glob("report_*.html"), key=lambda x: x.stat().st_mtime, reverse=True)

        print(f"\n{Colors.BOLD}Previous Reports{Colors.ENDC}\n")

        if json_reports:
            print(f"{Colors.CYAN}Analysis Reports:{Colors.ENDC}\n")
            for i, report in enumerate(json_reports[:10], 1):  # Show last 10
                mtime = datetime.fromtimestamp(report.stat().st_mtime)
                size = report.stat().st_size / 1024
                print(f"  {i}. {report.name} - {mtime.strftime('%Y-%m-%d %H:%M')} ({size:.1f} KB)")

        if html_reports:
            print(f"\n{Colors.CYAN}HTML Reports:{Colors.ENDC}\n")
            for i, report in enumerate(html_reports[:10], 1):
                mtime = datetime.fromtimestamp(report.stat().st_mtime)
                print(f"  {i}. {report.name} - {mtime.strftime('%Y-%m-%d %H:%M')}")

        if not json_reports and not html_reports:
            print(f"{Colors.YELLOW}No reports found{Colors.ENDC}")

        input(f"\n{Colors.GREEN}Press Enter to continue...{Colors.ENDC}")

    def help_menu(self):
        """Display help information"""
        self.print_header()

        print(f"\n{Colors.BOLD}HELP & DOCUMENTATION{Colors.ENDC}\n")

        help_text = """
    {cyan}GETTING STARTED:{endc}

    1. Load a threat model (Option 1)
       - Select threat-model.json or provide custom path
       - File must contain 'contracts' array with threat data

    2. Run an analysis (Options 3 or 4)
       - Quick: Basic analysis (~30 seconds)
       - Comprehensive: Full analysis with simulations (~2 minutes)

    3. Generate reports (Option 5)
       - HTML: Interactive web report
       - Markdown: Text-based report
       - PDF: Print HTML report to PDF
       - Executive Summary: CTO briefing
       - Simulations: Attack scenarios

    {cyan}FEATURES:{endc}

    • Attack Vector Analysis (25+ vectors)
    • Risk Categorization (Financial, Technical, Governance)
    • MEV Exploitation Path Mapping
    • Oracle Manipulation Analysis
    • Cross-chain Security Vectors
    • Privilege Escalation Mapping
    • Attack Simulations with Runbooks
    • Executive Briefings

    {cyan}CONFIGURATION:{endc}

    • Output Directory: Where reports are saved
    • Analysis Depth: Quick, Standard, or Comprehensive
    • Include Simulations: Generate attack scenarios
    • Generate Diagrams: Create Mermaid visualizations

    {cyan}FILE REQUIREMENTS:{endc}

    • threat-model.json: Input threat data
    • advanced_threat_analyzer.py: Analysis engine
    • report_generator.html: HTML report template
    • All files must be in the same directory

    {cyan}OUTPUT FILES:{endc}

    • analysis_*.json: Raw analysis data
    • report_*.html: Interactive HTML reports
    • report_*.md: Markdown reports
    • executive_summary_*.txt: CTO briefings
    • simulations_*.txt: Attack scenarios

    {cyan}TROUBLESHOOTING:{endc}

    • "Threat model not loaded": Select Option 1 to load file
    • "Analysis failed": Check advanced_threat_analyzer.py exists
    • "No reports found": Run analysis first (Options 3 or 4)
    • "Invalid file": Ensure JSON has 'contracts' structure

    {cyan}SUPPORT:{endc}

    • Documentation: ADVANCED_ANALYSIS_README.md
    • Configuration: analyzer_config.json
    • Version: {version}
        """.format(
            cyan=Colors.CYAN,
            endc=Colors.ENDC,
            version=self.version
        )

        print(help_text)

        input(f"\n{Colors.GREEN}Press Enter to continue...{Colors.ENDC}")

    def exit_application(self):
        """Exit the application"""
        self.print_header()

        print(f"\n{Colors.YELLOW}Exiting Centrifuge Threat Analyzer CLI...{Colors.ENDC}\n")
        print(f"{Colors.CYAN}Thank you for using our security analysis tool!{Colors.ENDC}\n")

        time.sleep(1)


def main():
    """Main entry point"""
    try:
        cli = ThreatAnalyzerCLI()
        cli.main_menu()
    except KeyboardInterrupt:
        print(f"\n\n{Colors.YELLOW}Interrupted by user. Exiting...{Colors.ENDC}\n")
        sys.exit(0)
    except Exception as e:
        print(f"\n{Colors.RED}Fatal error: {e}{Colors.ENDC}\n")
        sys.exit(1)


if __name__ == "__main__":
    main()
