"""
Bronze Tier Verification Script

Run this script to verify that all Bronze Tier components are properly set up.
"""

import sys
import subprocess
from pathlib import Path


def check_python_version():
    """Verify Python version is 3.13+"""
    version = sys.version_info
    print(f"\n{'='*50}")
    print("Checking Python Version")
    print(f"{'='*50}")
    print(f"Current version: {version.major}.{version.minor}.{version.micro}")
    
    if version.major >= 3 and version.minor >= 13:
        print("[OK] Python version OK (3.13+)")
        return True
    else:
        print("[FAIL] Python version too old (need 3.13+)")
        return False


def check_watchdog():
    """Verify watchdog is installed"""
    print(f"\n{'='*50}")
    print("Checking Watchdog Installation")
    print(f"{'='*50}")
    
    try:
        import watchdog
        print("[OK] Watchdog installed")
        return True
    except ImportError:
        print("[FAIL] Watchdog not installed")
        print("  Run: pip install -r requirements.txt")
        return False


def check_claude_code():
    """Verify Claude Code is installed"""
    print(f"\n{'='*50}")
    print("Checking Claude Code Installation")
    print(f"{'='*50}")
    
    try:
        result = subprocess.run(
            ['claude', '--version'],
            capture_output=True,
            text=True,
            timeout=10
        )
        if result.returncode == 0:
            print(f"Claude Code: {result.stdout.strip()}")
            print("[OK] Claude Code installed")
            return True
        else:
            print("[FAIL] Claude Code not found")
            print("  Install: npm install -g @anthropic/claude-code")
            return False
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("[FAIL] Claude Code not found")
        print("  Install: npm install -g @anthropic/claude-code")
        return False


def check_vault_structure(vault_path: Path):
    """Verify Obsidian vault structure"""
    print(f"\n{'='*50}")
    print("Checking Vault Structure")
    print(f"{'='*50}")
    print(f"Vault path: {vault_path}")
    
    required_folders = [
        'Inbox',
        'Needs_Action',
        'Done',
        'Plans',
        'Pending_Approval',
        'Approved',
        'Rejected',
        'Logs',
        'Briefings',
        'Accounting',
        'Invoices'
    ]
    
    all_ok = True
    for folder in required_folders:
        folder_path = vault_path / folder
        if folder_path.exists() and folder_path.is_dir():
            print(f"[OK] /{folder}/")
        else:
            print(f"[FAIL] /{folder}/ - MISSING")
            all_ok = False
    
    return all_ok


def check_vault_files(vault_path: Path):
    """Verify required vault files exist"""
    print(f"\n{'='*50}")
    print("Checking Vault Files")
    print(f"{'='*50}")
    
    required_files = [
        'Dashboard.md',
        'Company_Handbook.md',
        'Business_Goals.md'
    ]
    
    all_ok = True
    for file in required_files:
        file_path = vault_path / file
        if file_path.exists():
            size = file_path.stat().st_size
            print(f"[OK] {file} ({size} bytes)")
        else:
            print(f"[FAIL] {file} - MISSING")
            all_ok = False
    
    return all_ok


def check_scripts():
    """Verify scripts exist"""
    print(f"\n{'='*50}")
    print("Checking Scripts")
    print(f"{'='*50}")

    # Scripts are in the same directory as this verification script
    base_path = Path(__file__).parent
    required_scripts = [
        'base_watcher.py',
        'filesystem_watcher.py',
        'orchestrator.py'
    ]

    all_ok = True
    for script in required_scripts:
        script_path = base_path / script
        if script_path.exists():
            size = script_path.stat().st_size
            print(f"[OK] AI_Employee_Vault/scripts/{script} ({size} bytes)")
        else:
            print(f"[FAIL] AI_Employee_Vault/scripts/{script} - MISSING")
            all_ok = False

    return all_ok


def check_skills():
    """Verify skills configuration"""
    print(f"\n{'='*50}")
    print("Checking Skills Configuration")
    print(f"{'='*50}")

    # Go up two levels from scripts folder to project root, then into skills
    base_path = Path(__file__).parent.parent.parent / 'skills'
    skills_file = base_path / 'SKILL.md'
    
    if skills_file.exists():
        size = skills_file.stat().st_size
        print(f"[OK] skills/SKILL.md ({size} bytes)")
        return True
    else:
        print("[FAIL] skills/SKILL.md - MISSING")
        return False


def main():
    """Run all verification checks"""
    print("\n" + "="*60)
    print("  AI Employee - Bronze Tier Verification")
    print("="*60)

    # Go up two levels from scripts folder to project root
    base_path = Path(__file__).parent.parent.parent
    vault_path = base_path / 'AI_Employee_Vault'
    
    results = []
    
    # Run all checks
    results.append(("Python Version", check_python_version()))
    results.append(("Watchdog", check_watchdog()))
    results.append(("Claude Code", check_claude_code()))
    results.append(("Vault Structure", check_vault_structure(vault_path)))
    results.append(("Vault Files", check_vault_files(vault_path)))
    results.append(("Scripts", check_scripts()))
    results.append(("Skills Config", check_skills()))
    
    # Summary
    print(f"\n{'='*60}")
    print("  VERIFICATION SUMMARY")
    print(f"{'='*60}")
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for name, result in results:
        status = "[PASS]" if result else "[FAIL]"
        print(f"  {status}: {name}")
    
    print(f"\n  Total: {passed}/{total} checks passed")
    
    if passed == total:
        print("\n  [OK] Bronze Tier setup is COMPLETE!")
        print("\n  Next steps:")
        print("  1. Start the watcher: python AI_Employee_Vault/scripts/filesystem_watcher.py")
        print("  2. Start the orchestrator: python AI_Employee_Vault/scripts/orchestrator.py")
        print("  3. Drop a file in AI_Employee_Vault/Inbox/")
        return 0
    else:
        print("\n  [FAIL] Some checks failed. Please review and fix the issues above.")
        print("\n  Refer to BRONZE_README.md for setup instructions.")
        return 1


if __name__ == '__main__':
    sys.exit(main())
