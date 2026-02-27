"""
Orchestrator - Master process for the AI Employee.

The orchestrator:
1. Monitors the Needs_Action folder for new items
2. Triggers Qwen Code to process pending items
3. Updates the Dashboard.md with current status
4. Manages the overall workflow

Bronze Tier Implementation: Basic orchestration with file-based triggering
"""

import os
import sys
import time
import logging
import subprocess
from pathlib import Path
from datetime import datetime
from typing import List, Optional


class Orchestrator:
    """
    Main orchestrator for the AI Employee system.

    Coordinates between watchers, Qwen Code, and the Obsidian vault.
    """
    
    def __init__(self, vault_path: str, check_interval: int = 30):
        """
        Initialize the orchestrator.
        
        Args:
            vault_path: Path to the Obsidian vault
            check_interval: Time in seconds between checks
        """
        self.vault_path = Path(vault_path)
        self.check_interval = check_interval
        
        # Define folders
        self.inbox = self.vault_path / 'Inbox'
        self.needs_action = self.vault_path / 'Needs_Action'
        self.done = self.vault_path / 'Done'
        self.plans = self.vault_path / 'Plans'
        self.pending_approval = self.vault_path / 'Pending_Approval'
        self.approved = self.vault_path / 'Approved'
        self.logs_path = self.vault_path / 'Logs'
        self.dashboard = self.vault_path / 'Dashboard.md'
        
        # Ensure all directories exist
        for folder in [self.inbox, self.needs_action, self.done, 
                       self.plans, self.pending_approval, self.approved, self.logs_path]:
            folder.mkdir(parents=True, exist_ok=True)
        
        # Setup logging
        self._setup_logging()
        
        # Track processed files
        self.processed_files = set()
        
        self.logger.info(f'Orchestrator initialized')
        self.logger.info(f'Vault path: {self.vault_path}')
    
    def _setup_logging(self):
        """Configure logging to file and console."""
        log_file = self.logs_path / f'orchestrator_{datetime.now().strftime("%Y%m%d")}.log'
        
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(log_file),
                logging.StreamHandler()
            ]
        )
        self.logger = logging.getLogger('Orchestrator')
    
    def check_needs_action(self) -> List[Path]:
        """
        Check for new items in Needs_Action folder.
        
        Returns:
            List[Path]: List of markdown files needing processing
        """
        pending_files = []
        
        if not self.needs_action.exists():
            return pending_files
        
        for file in self.needs_action.glob('*.md'):
            if file not in self.processed_files:
                pending_files.append(file)
        
        return pending_files
    
    def process_with_qwen(self, files: List[Path]):
        """
        Process files using Qwen Code.

        Args:
            files: List of markdown files to process
        """
        if not files:
            return

        self.logger.info(f'Processing {len(files)} file(s) with Qwen Code')

        # Create a processing prompt
        file_list = '\n'.join([f'- {f.name}' for f in files])
        prompt = f'''
Process the following files in the Needs_Action folder:

{file_list}

For each file:
1. Read and understand the content
2. Create a plan in /Plans folder with action items
3. Update the Dashboard.md with current status
4. If action requires approval, create file in /Pending_Approval
5. If no action needed, move to /Done

Follow the Company_Handbook.md rules at all times.
'''

        # Write prompt to a temporary file for Qwen
        prompt_file = self.vault_path / '_current_prompt.md'
        prompt_file.write_text(prompt)

        # Try to run Qwen Code if available
        try:
            self._run_qwen_code(str(prompt_file))
        except Exception as e:
            self.logger.warning(f'Qwen Code not available or failed: {e}')
            self.logger.info('Files remain in Needs_Action for manual processing')

        # Clean up prompt file
        if prompt_file.exists():
            prompt_file.unlink()

    def _run_qwen_code(self, prompt_file: str):
        """
        Run Qwen Code with the given prompt.

        Args:
            prompt_file: Path to the prompt file
        """
        import platform
        
        # Check if qwen command exists
        try:
            # On Windows, use qwen.cmd
            if platform.system() == 'Windows':
                result = subprocess.run(
                    ['qwen.cmd', '--version'],
                    capture_output=True,
                    text=True,
                    timeout=10,
                    shell=True
                )
            else:
                result = subprocess.run(
                    ['qwen', '--version'],
                    capture_output=True,
                    text=True,
                    timeout=10
                )
            self.logger.info(f'Qwen Code available: {result.stdout.strip()}')
        except (subprocess.CalledProcessError, FileNotFoundError) as e:
            self.logger.warning(f'Qwen Code version check failed: {e}')
            raise Exception('Qwen Code not installed or not in PATH')

        # Run Qwen Code with the vault as working directory
        if platform.system() == 'Windows':
            cmd = [
                'qwen.cmd',
                '--cwd', str(self.vault_path),
                prompt_file
            ]
        else:
            cmd = [
                'qwen',
                '--cwd', str(self.vault_path),
                prompt_file
            ]

        self.logger.info(f'Running: {" ".join(cmd)}')

        # Note: In Bronze tier, we just trigger Qwen interactively
        # For autonomous mode, we would use the Ralph Wiggum pattern
        subprocess.run(cmd, cwd=str(self.vault_path), shell=(platform.system() == 'Windows'))
    
    def update_dashboard(self):
        """Update the Dashboard.md with current status."""
        if not self.dashboard.exists():
            self.logger.warning('Dashboard.md not found')
            return

        # Count items in each folder
        needs_action_count = len(list(self.needs_action.glob('*.md')))
        pending_approval_count = len(list(self.pending_approval.glob('*.md')))
        done_today = len([f for f in self.done.glob('*.md')
                         if datetime.fromtimestamp(f.stat().st_mtime).date() == datetime.now().date()])

        # Read current dashboard with UTF-8 encoding
        content = self.dashboard.read_text(encoding='utf-8')

        # Update the status section (use ASCII-safe symbols for Windows compatibility)
        if needs_action_count > 0:
            status_pending = "[!] Needs attention"
        else:
            status_pending = "[OK] Clear"
        status_line = f'| Pending Actions | {needs_action_count} | {status_pending} |'
        
        if pending_approval_count > 0:
            status_approval = "[!] Needs attention"
        else:
            status_approval = "[OK] Clear"

        # Simple update - in production, use proper markdown parsing
        lines = content.split('\n')
        for i, line in enumerate(lines):
            if line.startswith('| Pending Actions |'):
                lines[i] = status_line
            elif line.startswith('| Pending Approvals |'):
                lines[i] = f'| Pending Approvals | {pending_approval_count} | {status_approval} |'
            elif line.startswith('| Tasks Completed Today |'):
                lines[i] = f'| Tasks Completed Today | {done_today} | - |'
            elif line.startswith('| Last Activity |'):
                lines[i] = f'| Last Activity | {datetime.now().strftime("%Y-%m-%d %H:%M")} | - |'

        # Write updated content with UTF-8 encoding
        self.dashboard.write_text('\n'.join(lines), encoding='utf-8')
        self.logger.info('Dashboard updated')
    
    def move_to_done(self, files: List[Path]):
        """
        Move processed files to Done folder.
        
        Args:
            files: List of files to move
        """
        for file in files:
            try:
                dest = self.done / file.name
                shutil.move(str(file), str(dest))
                self.processed_files.discard(file)
                self.logger.info(f'Moved to Done: {file.name}')
            except Exception as e:
                self.logger.error(f'Error moving {file.name}: {e}')
    
    def run(self):
        """
        Main run loop for the orchestrator.
        
        Continuously checks for pending items and processes them.
        """
        self.logger.info('Starting Orchestrator')
        self.logger.info(f'Check interval: {self.check_interval} seconds')
        
        try:
            while True:
                # Check for items needing action
                pending = self.check_needs_action()
                
                if pending:
                    self.logger.info(f'Found {len(pending)} pending item(s)')
                    self.process_with_qwen(pending)
                    self.update_dashboard()
                else:
                    # Still update dashboard periodically
                    self.update_dashboard()
                
                time.sleep(self.check_interval)
                
        except KeyboardInterrupt:
            self.logger.info('Orchestrator stopped by user')
        except Exception as e:
            self.logger.error(f'Fatal error: {e}')
            raise


def main():
    """Main entry point for running the orchestrator."""
    # Default to vault path (scripts folder is inside AI_Employee_Vault)
    if len(sys.argv) > 1:
        vault_path = Path(sys.argv[1])
    else:
        vault_path = Path(__file__).parent.parent
    
    if not vault_path.exists():
        print(f'Error: Vault path does not exist: {vault_path}')
        sys.exit(1)
    
    orchestrator = Orchestrator(str(vault_path.absolute()))
    orchestrator.run()


if __name__ == '__main__':
    # Import shutil for move_to_done
    import shutil
    main()
