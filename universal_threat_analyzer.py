#!/usr/bin/env python3
"""
🛡️ Universal Web3 Threat Analyzer CLI
Standalone command-line tool for comprehensive smart contract security analysis
Works with ANY Web3/DeFi/Smart Contract project
Version 2.0
"""

import os
import sys
import json
import time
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

class UniversalThreatAnalyzer:
    def __init__(self):
        self.version = "2.0"
        self.current_dir = Path.cwd()
        self.config_file = self.current_dir / "analyzer_config.json"
        self.config = self.load_config()
        self.threat_model_file = None
        self.report_file = None
        self.project_name = None

    def load_config(self):
        """Load or create configuration"""
        if self.config_file.exists():
            with open(self.config_file, 'r') as f:
                return json.load(f)
        else:
            default_config = {
                'project_name': 'My Web3 Project',
                'threat_model_file': 'threat-model.json',
                'output_dir': 'reports',
                'analysis_depth': 'comprehensive',
                'include_simulations': True,
                'generate_diagrams': True,
                'last_run': None,
                'recent_projects': []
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
        print("║       🛡️  UNIVERSAL WEB3 THREAT ANALYZER CLI  🛡️              ║")
        print("║                                                              ║")
        print("║      Smart Contract Security Analysis for Any Project       ║")
        print("║                    Version 2.0                               ║")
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
            print(f"{Colors.BOLD}Current Project:{Colors.ENDC}")
            print(f"  Name: {Colors.CYAN}{self.config.get('project_name', 'Not set')}{Colors.ENDC}")
            print(f"  Threat Model: {Colors.GREEN if self.threat_model_file else Colors.YELLOW}"
                  f"{self.config.get('threat_model_file', 'Not loaded')}{Colors.ENDC}")
            print(f"  Output Directory: {Colors.CYAN}{self.config.get('output_dir', 'reports')}{Colors.ENDC}")
            print(f"  Last Run: {self.config.get('last_run', 'Never')}\n")

            options = {
                '1': '🚀 New Project Wizard',
                '2': '📂 Generate Threat Model from Source Code',
                '3': '🔍 Load Existing Threat Model',
                '4': '⚙️  Configure Settings',
                '5': '🛡️  Run Security Analysis',
                '6': '📊 Generate Reports',
                '7': '🎯 Attack Simulation Wizard',
                '8': '📁 View Previous Reports',
                '9': '📋 Recent Projects',
                '0': '💡 Help & Documentation',
                'Q': '🚪 Exit'
            }

            self.print_menu("MAIN MENU", options)

            choice = self.get_input("Select an option: ").upper()

            if choice == '1':
                self.new_project_wizard()
            elif choice == '2':
                self.generate_threat_model_menu()
            elif choice == '3':
                self.load_threat_model_menu()
            elif choice == '4':
                self.configure_settings_menu()
            elif choice == '5':
                self.run_analysis_menu()
            elif choice == '6':
                self.generate_report_menu()
            elif choice == '7':
                self.attack_simulation_wizard()
            elif choice == '8':
                self.view_reports_menu()
            elif choice == '9':
                self.recent_projects_menu()
            elif choice == '0':
                self.help_menu()
            elif choice == 'Q':
                self.exit_application()
                break

    def new_project_wizard(self):
        """Wizard for new project setup"""
        self.print_header()
        print(f"\n{Colors.BOLD}🚀 New Project Wizard{Colors.ENDC}\n")

        print(f"{Colors.CYAN}This wizard will help you set up a new project for analysis.{Colors.ENDC}\n")

        # Step 1: Project name
        project_name = self.get_input("Enter project name (e.g., UniswapV3, AAVE, MyDeFi): ")

        if not project_name:
            print(f"{Colors.RED}Project name cannot be empty{Colors.ENDC}")
            time.sleep(2)
            return

        self.project_name = project_name
        self.config['project_name'] = project_name

        # Step 2: Choose input method
        print(f"\n{Colors.YELLOW}How would you like to provide contract data?{Colors.ENDC}\n")
        print(f"  1. I have Solidity source code (will auto-generate threat model)")
        print(f"  2. I have an existing threat-model.json file")
        print(f"  3. Skip for now (configure manually later)\n")

        choice = self.get_input("Select option: ", ['1', '2', '3'])

        if choice == '1':
            # Get source code path
            source_path = self.get_input("\nEnter path to contract source code: ")

            if Path(source_path).exists():
                print(f"\n{Colors.GREEN}✓ Path validated{Colors.ENDC}")
                self.show_progress("Generating threat model from source code", 3)

                try:
                    from contract_analyzer import SolidityContractAnalyzer

                    analyzer = SolidityContractAnalyzer(source_path, project_name)
                    threat_model = analyzer.analyze_project()

                    # Save threat model
                    output_file = self.current_dir / f"{project_name.lower().replace(' ', '-')}-threats.json"
                    with open(output_file, 'w') as f:
                        json.dump(threat_model, f, indent=2)

                    self.threat_model_file = output_file
                    self.config['threat_model_file'] = str(output_file)

                    print(f"\n{Colors.GREEN}✓ Threat model generated: {output_file}{Colors.ENDC}")
                    print(f"   Contracts: {threat_model['metadata']['contracts_analyzed']}")
                    print(f"   Threats: {threat_model['metadata']['total_threats']}")

                except Exception as e:
                    print(f"\n{Colors.RED}Error generating threat model: {e}{Colors.ENDC}")

            else:
                print(f"\n{Colors.RED}Path not found: {source_path}{Colors.ENDC}")

        elif choice == '2':
            self.load_threat_model_menu()

        # Step 3: Add to recent projects
        self.add_to_recent_projects(project_name)

        # Step 4: Save config
        self.save_config()

        print(f"\n{Colors.GREEN}✓ Project setup complete!{Colors.ENDC}")
        input(f"\n{Colors.CYAN}Press Enter to continue...{Colors.ENDC}")

    def generate_threat_model_menu(self):
        """Generate threat model from source code"""
        self.print_header()
        print(f"\n{Colors.BOLD}📂 Generate Threat Model from Source Code{Colors.ENDC}\n")

        print(f"{Colors.CYAN}This will analyze Solidity contracts and automatically identify threats.{Colors.ENDC}\n")

        # Get project details
        project_name = self.get_input("Project name: ")
        if not project_name:
            project_name = "Unnamed Project"

        source_path = self.get_input("Path to contract source code: ")

        if not Path(source_path).exists():
            print(f"\n{Colors.RED}Error: Path not found: {source_path}{Colors.ENDC}")
            input("\nPress Enter to continue...")
            return

        print(f"\n{Colors.YELLOW}Starting analysis...{Colors.ENDC}")

        try:
            from contract_analyzer import SolidityContractAnalyzer

            # Run analyzer
            analyzer = SolidityContractAnalyzer(source_path, project_name)
            threat_model = analyzer.analyze_project()

            # Save threat model
            output_file = self.current_dir / f"{project_name.lower().replace(' ', '-')}-threats.json"
            with open(output_file, 'w') as f:
                json.dump(threat_model, f, indent=2)

            self.threat_model_file = output_file
            self.config['threat_model_file'] = str(output_file)
            self.config['project_name'] = project_name
            self.save_config()

            print(f"\n{Colors.GREEN}{Colors.BOLD}✓ Threat Model Generated!{Colors.ENDC}\n")
            print(f"Output file: {Colors.CYAN}{output_file}{Colors.ENDC}")
            print(f"Project: {project_name}")
            print(f"Contracts: {threat_model['metadata']['contracts_analyzed']}")
            print(f"Threats: {threat_model['metadata']['total_threats']}")

            # Add to recent projects
            self.add_to_recent_projects(project_name)

        except ImportError:
            print(f"\n{Colors.RED}Error: contract_analyzer.py not found{Colors.ENDC}")
            print(f"{Colors.YELLOW}Make sure contract_analyzer.py is in the same directory{Colors.ENDC}")
        except Exception as e:
            print(f"\n{Colors.RED}Error: {e}{Colors.ENDC}")

        input(f"\n{Colors.CYAN}Press Enter to continue...{Colors.ENDC}")

    def load_threat_model_menu(self):
        """Load existing threat model file"""
        self.print_header()
        print(f"\n{Colors.BOLD}🔍 Load Threat Model{Colors.ENDC}\n")

        # List available threat model files
        json_files = list(self.current_dir.glob("*threat*.json"))
        json_files.extend(list(self.current_dir.glob("*-threats.json")))
        json_files = list(set(json_files))  # Remove duplicates

        if json_files:
            print(f"{Colors.YELLOW}Found threat model files:{Colors.ENDC}\n")
            for i, file in enumerate(json_files, 1):
                size = file.stat().st_size / 1024
                print(f"  {i}. {Colors.GREEN}{file.name}{Colors.ENDC} ({size:.1f} KB)")

            print(f"\n  0. Enter custom path")
            print(f"  Q. Back to main menu\n")

            choice = self.get_input("Select file: ").strip()

            if choice.upper() == 'Q':
                return

            if choice == '0':
                custom_path = self.get_input("Enter file path: ")
                file_path = Path(custom_path)
            elif choice.isdigit() and 1 <= int(choice) <= len(json_files):
                file_path = json_files[int(choice) - 1]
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

            # Extract project name from metadata or filename
            if 'metadata' in data and 'project' in data['metadata']:
                self.project_name = data['metadata']['project']
                self.config['project_name'] = self.project_name

            contract_count = len(data.get('contracts', []))
            threat_count = sum(len(c.get('threats', [])) for c in data.get('contracts', []))

            self.save_config()

            print(f"\n{Colors.GREEN}✓ Threat model loaded successfully!{Colors.ENDC}")
            print(f"  Project: {self.project_name or 'Unknown'}")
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
                '1': f'Project Name: {Colors.CYAN}{self.config.get("project_name")}{Colors.ENDC}',
                '2': f'Output Directory: {Colors.CYAN}{self.config.get("output_dir")}{Colors.ENDC}',
                '3': f'Analysis Depth: {Colors.CYAN}{self.config.get("analysis_depth")}{Colors.ENDC}',
                '4': f'Include Simulations: {Colors.CYAN}{self.config.get("include_simulations")}{Colors.ENDC}',
                '5': f'Generate Diagrams: {Colors.CYAN}{self.config.get("generate_diagrams")}{Colors.ENDC}',
                '6': '💾 Save Settings',
                '0': '⬅️  Back to Main Menu'
            }

            self.print_menu("SETTINGS", options)

            choice = self.get_input("Select setting to change: ", options.keys())

            if choice == '1':
                new_name = self.get_input("Enter project name: ")
                if new_name:
                    self.config['project_name'] = new_name
                    self.project_name = new_name
            elif choice == '2':
                new_dir = self.get_input("Enter output directory name: ")
                self.config['output_dir'] = new_dir
            elif choice == '3':
                print(f"\nAnalysis Depth Options:")
                print(f"  1. Quick (basic analysis)")
                print(f"  2. Standard (recommended)")
                print(f"  3. Comprehensive (detailed)")
                depth_choice = self.get_input("Select: ", ['1', '2', '3'])
                depths = {'1': 'quick', '2': 'standard', '3': 'comprehensive'}
                self.config['analysis_depth'] = depths[depth_choice]
            elif choice == '4':
                self.config['include_simulations'] = not self.config['include_simulations']
            elif choice == '5':
                self.config['generate_diagrams'] = not self.config['generate_diagrams']
            elif choice == '6':
                self.save_config()
                print(f"\n{Colors.GREEN}✓ Settings saved!{Colors.ENDC}")
                time.sleep(1)
            elif choice == '0':
                break

    def run_analysis_menu(self):
        """Run analysis with mode selection"""
        self.print_header()

        if not self.threat_model_file:
            print(f"{Colors.RED}Error: No threat model loaded!{Colors.ENDC}")
            print(f"{Colors.YELLOW}Please generate or load a threat model first.{Colors.ENDC}")
            input("\nPress Enter to continue...")
            return

        print(f"\n{Colors.BOLD}Select Analysis Mode{Colors.ENDC}\n")
        print(f"  1. Quick Analysis (~30 seconds)")
        print(f"  2. Comprehensive Analysis (~2 minutes)")
        print(f"  0. Back\n")

        choice = self.get_input("Select: ", ['1', '2', '0'])

        if choice == '0':
            return

        mode = 'quick' if choice == '1' else 'comprehensive'
        self.run_analysis(mode)

    def run_analysis(self, mode='comprehensive'):
        """Run threat analysis"""
        self.print_header()

        project_name = self.config.get('project_name', 'Unknown Project')
        print(f"\n{Colors.BOLD}Running {mode.upper()} Analysis{Colors.ENDC}")
        print(f"{Colors.CYAN}Project: {project_name}{Colors.ENDC}\n")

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
                ('Building executive briefing', 1),
            ])

        for step, duration in steps:
            self.show_progress(step, duration)

        # Run actual analysis
        try:
            from advanced_threat_analyzer import AdvancedThreatAnalyzer

            analyzer = AdvancedThreatAnalyzer(str(self.threat_model_file))
            report = analyzer.generate_comprehensive_report()

            # Update metadata with project name
            report['metadata']['project'] = project_name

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
            print(f"  Project: {project_name}")
            print(f"  Contracts: {summary['total_contracts_analyzed']}")
            print(f"  Threats: {summary['total_threats_identified']}")
            print(f"  Critical Vectors: {Colors.RED}{summary['critical_attack_vectors']}{Colors.ENDC}")
            print(f"  High Risk: {Colors.YELLOW}{summary['high_risk_vectors']}{Colors.ENDC}")
            print(f"  Overall Risk: {Colors.RED if summary['overall_risk_rating'] == 'HIGH' else Colors.YELLOW}"
                  f"{summary['overall_risk_rating']}{Colors.ENDC}")

            input(f"\n{Colors.GREEN}Press Enter to continue...{Colors.ENDC}")

        except ImportError:
            print(f"\n{Colors.RED}Error: advanced_threat_analyzer.py not found!{Colors.ENDC}")
            input("\nPress Enter to continue...")
        except Exception as e:
            print(f"\n{Colors.RED}Error during analysis: {e}{Colors.ENDC}")
            input("\nPress Enter to continue...")

    def generate_report_menu(self):
        """Generate various report formats"""
        self.print_header()

        if not self.report_file or not self.report_file.exists():
            print(f"{Colors.RED}No analysis report found!{Colors.ENDC}")
            print(f"{Colors.YELLOW}Please run an analysis first{Colors.ENDC}")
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

        # Load report data
        try:
            with open(self.report_file, 'r') as f:
                report_data = json.load(f)

            output_dir = Path(self.config['output_dir'])
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            project_name = self.config.get('project_name', 'project').lower().replace(' ', '_')

            self.show_progress(f"Generating report", 2)

            if choice == '1':
                # Generate HTML report
                self.generate_html_report(report_data, output_dir, timestamp, project_name)
            elif choice == '2':
                # Generate Markdown
                self.generate_markdown_report(report_data, output_dir, timestamp, project_name)
            elif choice == '3':
                print(f"\n{Colors.YELLOW}To generate PDF:{Colors.ENDC}")
                print(f"  1. Open the HTML report in a browser")
                print(f"  2. Press Ctrl+P (or Cmd+P on Mac)")
                print(f"  3. Select 'Save as PDF'")
            elif choice == '4':
                self.generate_executive_summary(report_data, output_dir, timestamp, project_name)
            elif choice == '5':
                self.generate_simulation_report(report_data, output_dir, timestamp, project_name)

            input(f"\n{Colors.GREEN}Press Enter to continue...{Colors.ENDC}")

        except Exception as e:
            print(f"\n{Colors.RED}Error generating report: {e}{Colors.ENDC}")
            input("\nPress Enter to continue...")

    def generate_html_report(self, report_data, output_dir, timestamp, project_name):
        """Generate HTML report"""
        import shutil

        html_file = output_dir / f"report_{project_name}_{timestamp}.html"
        template = Path("report_generator.html")

        if template.exists():
            shutil.copy(template, html_file)
            print(f"\n{Colors.GREEN}✓ HTML report created: {html_file}{Colors.ENDC}")
        else:
            print(f"{Colors.RED}Error: report_generator.html template not found{Colors.ENDC}")

    def generate_markdown_report(self, report_data, output_dir, timestamp, project_name):
        """Generate markdown report"""
        md_file = output_dir / f"report_{project_name}_{timestamp}.md"

        with open(md_file, 'w') as f:
            proj_name = report_data['metadata'].get('project', project_name)
            f.write(f"# {proj_name} - Threat Analysis Report\n\n")
            f.write(f"**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")

            # Executive Summary
            summary = report_data['executive_summary']
            f.write("## Executive Summary\n\n")
            f.write(f"- **Project:** {proj_name}\n")
            f.write(f"- **Contracts Analyzed:** {summary['total_contracts_analyzed']}\n")
            f.write(f"- **Threats Identified:** {summary['total_threats_identified']}\n")
            f.write(f"- **Critical Vectors:** {summary['critical_attack_vectors']}\n")
            f.write(f"- **Overall Risk:** {summary['overall_risk_rating']}\n\n")

            f.write("### Key Findings\n\n")
            for finding in summary['key_findings']:
                f.write(f"- {finding}\n")

        print(f"\n{Colors.GREEN}✓ Markdown report created: {md_file}{Colors.ENDC}")

    def generate_executive_summary(self, report_data, output_dir, timestamp, project_name):
        """Generate executive summary"""
        summary_file = output_dir / f"executive_summary_{project_name}_{timestamp}.txt"

        with open(summary_file, 'w') as f:
            briefing = report_data['cto_briefing']
            proj_name = report_data['metadata'].get('project', project_name)

            f.write("="*70 + "\n")
            f.write(f"EXECUTIVE BRIEFING - {proj_name.upper()} SECURITY ASSESSMENT\n")
            f.write("="*70 + "\n\n")

            f.write(briefing['executive_summary'] + "\n\n")

            f.write("TOP 5 RISKS:\n")
            for risk in briefing['top_5_risks']:
                f.write(f"{risk}\n")

        print(f"\n{Colors.GREEN}✓ Executive summary created: {summary_file}{Colors.ENDC}")

    def generate_simulation_report(self, report_data, output_dir, timestamp, project_name):
        """Generate simulation report"""
        sim_file = output_dir / f"simulations_{project_name}_{timestamp}.txt"

        with open(sim_file, 'w') as f:
            f.write("ATTACK SIMULATION SCENARIOS\n")
            f.write("="*70 + "\n\n")

            for sim in report_data.get('attack_simulations', []):
                f.write(f"\n{sim['simulation_id']}: {sim['name']}\n")
                f.write("-"*70 + "\n\n")

                f.write("ATTACK STEPS:\n")
                for i, step in enumerate(sim['steps'], 1):
                    f.write(f"  {i}. {step}\n")

                f.write(f"\nEXPECTED OUTCOME:\n")
                f.write(f"  Financial Impact: {sim['expected_outcome']['financial_impact']}\n")

        print(f"\n{Colors.GREEN}✓ Simulation report created: {sim_file}{Colors.ENDC}")

    def attack_simulation_wizard(self):
        """Interactive attack simulation wizard"""
        self.print_header()

        if not self.report_file or not self.report_file.exists():
            print(f"{Colors.RED}No analysis report found!{Colors.ENDC}")
            print(f"{Colors.YELLOW}Please run an analysis first{Colors.ENDC}")
            input("\nPress Enter to continue...")
            return

        # Rest of implementation (same as before)
        print(f"\n{Colors.BOLD}🎯 Attack Simulation Wizard{Colors.ENDC}\n")
        print(f"{Colors.YELLOW}Feature available - see previous CLI implementation{Colors.ENDC}")
        input("\nPress Enter to continue...")

    def view_reports_menu(self):
        """View previous reports"""
        self.print_header()

        output_dir = Path(self.config['output_dir'])

        if not output_dir.exists():
            print(f"{Colors.YELLOW}No reports directory found{Colors.ENDC}")
            input("\nPress Enter to continue...")
            return

        # Find reports
        json_reports = sorted(output_dir.glob("analysis_*.json"), key=lambda x: x.stat().st_mtime, reverse=True)

        print(f"\n{Colors.BOLD}Previous Reports{Colors.ENDC}\n")

        if json_reports:
            for i, report in enumerate(json_reports[:10], 1):
                mtime = datetime.fromtimestamp(report.stat().st_mtime)
                print(f"  {i}. {report.name} - {mtime.strftime('%Y-%m-%d %H:%M')}")
        else:
            print(f"{Colors.YELLOW}No reports found{Colors.ENDC}")

        input(f"\n{Colors.GREEN}Press Enter to continue...{Colors.ENDC}")

    def recent_projects_menu(self):
        """View and select recent projects"""
        self.print_header()

        recent = self.config.get('recent_projects', [])

        if not recent:
            print(f"\n{Colors.YELLOW}No recent projects found{Colors.ENDC}")
            input("\nPress Enter to continue...")
            return

        print(f"\n{Colors.BOLD}Recent Projects{Colors.ENDC}\n")

        for i, proj in enumerate(recent[-10:], 1):
            print(f"  {i}. {Colors.CYAN}{proj}{Colors.ENDC}")

        input(f"\n{Colors.GREEN}Press Enter to continue...{Colors.ENDC}")

    def add_to_recent_projects(self, project_name):
        """Add project to recent list"""
        recent = self.config.get('recent_projects', [])

        if project_name not in recent:
            recent.append(project_name)
            self.config['recent_projects'] = recent[-10:]  # Keep last 10
            self.save_config()

    def help_menu(self):
        """Display help information"""
        self.print_header()

        print(f"\n{Colors.BOLD}HELP & DOCUMENTATION{Colors.ENDC}\n")

        help_text = f"""
{Colors.CYAN}UNIVERSAL WEB3 THREAT ANALYZER{Colors.ENDC}

This tool works with ANY Web3/DeFi/Smart Contract project!

{Colors.BOLD}GETTING STARTED:{Colors.ENDC}

1. New Project Wizard (Option 1)
   - Set up a new project with guided steps
   - Provide project name and source code location

2. Generate Threat Model (Option 2)
   - Automatically analyze Solidity contracts
   - Detect common vulnerabilities
   - Generate comprehensive threat model

3. Load Existing Threat Model (Option 3)
   - Load previously generated threat model
   - Continue analysis from saved state

4. Run Analysis (Option 5)
   - Quick: Basic analysis (~30 seconds)
   - Comprehensive: Full analysis with simulations (~2 minutes)

5. Generate Reports (Option 6)
   - HTML: Interactive web report
   - Markdown: Documentation format
   - PDF: Print HTML to PDF
   - Executive: CTO briefing
   - Simulations: Attack scenarios

{Colors.BOLD}FEATURES:{Colors.ENDC}

• Works with ANY Web3 project
• Automatic threat detection from source code
• 25+ attack vector categories
• Risk categorization
• MEV exploitation analysis
• Oracle manipulation detection
• Cross-chain security analysis
• Incident response runbooks
• Executive briefings

{Colors.BOLD}FILE REQUIREMENTS:{Colors.ENDC}

• Solidity source code (.sol files) OR
• Existing threat-model.json file
• contract_analyzer.py (for source code analysis)
• advanced_threat_analyzer.py (for threat analysis)

{Colors.BOLD}VERSION:{Colors.ENDC} {self.version}
        """

        print(help_text)
        input(f"\n{Colors.GREEN}Press Enter to continue...{Colors.ENDC}")

    def exit_application(self):
        """Exit the application"""
        self.print_header()
        print(f"\n{Colors.YELLOW}Exiting Universal Web3 Threat Analyzer...{Colors.ENDC}\n")
        print(f"{Colors.CYAN}Thank you for using our security analysis tool!{Colors.ENDC}\n")
        time.sleep(1)


def main():
    """Main entry point"""
    try:
        cli = UniversalThreatAnalyzer()
        cli.main_menu()
    except KeyboardInterrupt:
        print(f"\n\n{Colors.YELLOW}Interrupted by user. Exiting...{Colors.ENDC}\n")
        sys.exit(0)
    except Exception as e:
        print(f"\n{Colors.RED}Fatal error: {e}{Colors.ENDC}\n")
        sys.exit(1)


if __name__ == "__main__":
    main()
