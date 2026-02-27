# AI Employee - Bronze Tier Setup Guide

## Overview

This Bronze Tier implementation provides the foundation for your Personal AI Employee:

- ✅ Obsidian vault with Dashboard.md and Company_Handbook.md
- ✅ File System Watcher script (monitors Inbox folder)
- ✅ Orchestrator to trigger Claude Code processing
- ✅ Basic folder structure: /Inbox, /Needs_Action, /Done
- ✅ Agent Skills configuration for Claude Code

**Estimated Setup Time:** 30 minutes

---

## Prerequisites

Ensure you have the following installed:

| Software | Version | Purpose |
|----------|---------|---------|
| [Python](https://www.python.org/downloads/) | 3.13+ | Watcher scripts |
| [Claude Code](https://claude.com/product/claude-code) | Latest | Reasoning engine |
| [Obsidian](https://obsidian.md/download) | v1.10.6+ | Dashboard (optional for viewing) |

---

## Quick Start

### Step 1: Install Python Dependencies

```bash
cd E:\hackthaon\FTE\YT-FTE-CLASS\Hack0-FTE
pip install -r requirements.txt
```

### Step 2: Verify Installation

```bash
# Check Python version
python --version

# Check watchdog installation
python -c "import watchdog; print('watchdog OK')"

# Check Claude Code
claude --version
```

### Step 3: Start the File System Watcher

Open a terminal and run:

```bash
cd E:\hackthaon\FTE\YT-FTE-CLASS\Hack0-FTE
python AI_Employee_Vault/scripts/filesystem_watcher.py
```

The watcher will:
- Monitor the `AI_Employee_Vault/Inbox` folder
- Create action files when new files are dropped
- Log activity to `AI_Employee_Vault/Logs/`

### Step 4: Start the Orchestrator (in a new terminal)

```bash
cd E:\hackthaon\FTE\YT-FTE-CLASS\Hack0-FTE
python AI_Employee_Vault/scripts/orchestrator.py
```

The orchestrator will:
- Check for items in `Needs_Action` folder
- Trigger Claude Code to process pending items
- Update Dashboard.md with current status

---

## Usage

### Processing Files

1. **Drop a file** into `AI_Employee_Vault/Inbox/`
2. **Watcher detects** the file and creates a `.md` action file in `Needs_Action/`
3. **Orchestrator triggers** Claude Code to process the file
4. **Claude creates** a plan and updates Dashboard.md
5. **Completed items** are moved to `Done/`

### Example: Process a Text File

```bash
# Create a test file
echo "Please review this document and summarize the key points." > AI_Employee_Vault/Inbox/test_document.txt

# The watcher will detect it and create:
# AI_Employee_Vault/Needs_Action/FILE_20260226_120000_test_document.txt.md

# The orchestrator will trigger Claude to:
# 1. Read the file
# 2. Create a plan in /Plans/
# 3. Update Dashboard.md
# 4. Move to /Done when complete
```

### Manual Claude Code Usage

You can also manually trigger Claude Code:

```bash
cd AI_Employee_Vault
claude "Check /Needs_Action folder and process any pending files. Create plans and update the dashboard."
```

---

## Folder Structure

```
AI_Employee_Vault/
├── Dashboard.md              # Main status dashboard
├── Company_Handbook.md       # Rules and guidelines
├── Business_Goals.md         # Your business objectives
├── Inbox/                    # Drop files here
├── Needs_Action/             # Files awaiting processing
├── Plans/                    # Generated action plans
├── Done/                     # Completed tasks
├── Pending_Approval/         # Awaiting your decision
├── Approved/                 # Approved actions
├── Rejected/                 # Declined actions
└── Logs/                     # System logs
```

---

## Configuration

### Environment Variables (Optional)

Create a `.env` file for future integrations:

```bash
# .env (DO NOT COMMIT TO GIT)
DRY_RUN=true
LOG_LEVEL=INFO
```

### Watcher Configuration

Edit `AI_Employee_Vault/scripts/filesystem_watcher.py` to customize:

```python
# Check interval (default: event-driven)
check_interval = 5  # seconds

# Monitored folder
drop_folder = vault_path / 'Inbox'
```

### Orchestrator Configuration

Edit `AI_Employee_Vault/scripts/orchestrator.py` to customize:

```python
# Check interval
check_interval = 30  # seconds

# Claude Code command
claude_cmd = 'claude'  # or full path
```

---

## Testing

### Test the Watcher

1. Start the watcher: `python AI_Employee_Vault/scripts/filesystem_watcher.py`
2. Drop a file in `AI_Employee_Vault/Inbox/`
3. Check `AI_Employee_Vault/Needs_Action/` for the created `.md` file
4. Check `AI_Employee_Vault/Logs/` for watcher logs

### Test the Orchestrator

1. Start the orchestrator: `python AI_Employee_Vault/scripts/orchestrator.py`
2. Ensure there are files in `Needs_Action/`
3. Verify Claude Code is triggered
4. Check Dashboard.md is updated

---

## Troubleshooting

### Watcher Not Detecting Files

- Ensure the watcher is running
- Check logs in `AI_Employee_Vault/Logs/watcher_*.log`
- Verify file permissions on the Inbox folder

### Claude Code Not Found

```bash
# Install Claude Code
npm install -g @anthropic/claude-code

# Verify installation
claude --version
```

### Orchestrator Not Processing Files

- Check if Claude Code is installed and in PATH
- Review logs in `AI_Employee_Vault/Logs/orchestrator_*.log`
- Ensure vault path is correct

---

## Next Steps (Silver Tier)

After mastering Bronze tier, consider adding:

1. **Gmail Watcher** - Monitor email inbox
2. **WhatsApp Watcher** - Monitor messages (Playwright)
3. **MCP Server** - Send emails, post to social media
4. **Approval Workflow** - Human-in-the-loop for sensitive actions
5. **Scheduled Tasks** - cron/Task Scheduler integration

---

## Submission Checklist (Bronze Tier)

- [ ] Obsidian vault created with all folders
- [ ] Dashboard.md exists and is updated
- [ ] Company_Handbook.md exists with rules
- [ ] File System Watcher runs without errors
- [ ] Orchestrator triggers Claude Code
- [ ] Files dropped in Inbox are processed
- [ ] Completed files move to Done folder
- [ ] Logs are being generated

---

## Resources

- [Main Hackathon Document](./Personal%20AI%20Employee%20Hackathon%200_%20Building%20Autonomous%20FTEs%20in%202026.md)
- [Agent Skills Documentation](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)
- [Claude Code Documentation](https://agentfactory.panaversity.org/docs/AI-Tool-Landscape/claude-code-features-and-workflows)

---

*AI Employee v0.1 - Bronze Tier*
