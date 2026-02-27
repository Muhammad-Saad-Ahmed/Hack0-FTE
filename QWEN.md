# Personal AI Employee (Hack0-FTE)

## Project Overview

This is a **hackathon project** for building a "Digital FTE" (Full-Time Equivalent) — an autonomous AI employee that manages personal and business affairs 24/7. The system uses **Claude Code** as the reasoning engine and **Obsidian** as the local-first dashboard/memory.

**Architecture:** Local-first, agent-driven, human-in-the-loop automation system.

**Core Components:**
- **Brain:** Claude Code (reasoning engine)
- **Memory/GUI:** Obsidian (local Markdown vault)
- **Senses:** Python "Watcher" scripts (monitor Gmail, WhatsApp, filesystems)
- **Hands:** MCP (Model Context Protocol) servers for external actions
- **Persistence:** "Ralph Wiggum" loop pattern for autonomous multi-step task completion

## Directory Structure

```
Hack0-FTE/
├── Personal AI Employee Hackathon 0_ Building Autonomous FTEs in 2026.md  # Main hackathon blueprint
├── skills-lock.json          # Skill dependencies configuration
├── AI_Employee_Vault/        # Obsidian vault with scripts
│   ├── scripts/              # Python watcher scripts
│   ├── Inbox/
│   ├── Needs_Action/
│   ├── Done/
│   └── ...
├── .qwen/skills/             # Qwen skills (browsing-with-playwright)
└── .git/
```

## Key Technologies

| Component | Technology | Purpose |
|-----------|------------|---------|
| Reasoning Engine | Claude Code | Primary AI agent |
| Dashboard | Obsidian | Local Markdown knowledge base |
| Automation | Python 3.13+ | Watcher scripts, orchestration |
| Web Automation | Playwright MCP | Browser interactions |
| External APIs | MCP Servers | Gmail, WhatsApp, Banking, Social Media |
| Version Control | Git/GitHub Desktop | Vault synchronization |

## Hackathon Tiers

| Tier | Description | Estimated Time |
|------|-------------|----------------|
| **Bronze** | Foundation (1 Watcher, Obsidian dashboard, basic Claude integration) | 8-12 hours |
| **Silver** | Functional Assistant (2+ Watchers, MCP servers, HITL workflow) | 20-30 hours |
| **Gold** | Autonomous Employee (Full integration, Odoo accounting, multi-MCP) | 40+ hours |
| **Platinum** | Cloud + Local Executive (24/7 deployment, dual-agent sync) | 60+ hours |

## Development Workflow

### Prerequisites

1. **Install Required Software:**
   - Claude Code (active subscription)
   - Obsidian v1.10.6+
   - Python 3.13+
   - Node.js v24+ LTS
   - GitHub Desktop

2. **Setup Obsidian Vault:**
   ```
   /Inbox          # New items to process
   /Needs_Action   # Items requiring AI attention
   /Plans          # Generated action plans
   /Done           # Completed tasks
   /Pending_Approval  # Awaiting human approval
   /Approved       # Approved actions ready to execute
   /Logs           # Audit logs
   ```

3. **Configure MCP Servers:**
   - Email MCP (Gmail integration)
   - Browser MCP (Playwright for web automation)
   - Custom MCPs for domain-specific actions

### Building & Running

**Start Playwright MCP Server:**
```bash
bash .qwen/skills/browsing-with-playwright/scripts/start-server.sh
```

**Verify Server:**
```bash
python3 .qwen/skills/browsing-with-playwright/scripts/verify.py
```

**Stop Server:**
```bash
bash .qwen/skills/browsing-with-playwright/scripts/stop-server.sh
```

**Run Watcher Scripts (Gold Tier):**
```bash
# Using PM2 for process management
npm install -g pm2
cd AI_Employee_Vault/scripts
pm2 start gmail_watcher.py --interpreter python3
pm2 start whatsapp_watcher.py --interpreter python3
pm2 save
pm2 startup
```

**Start Ralph Wiggum Loop (Autonomous Mode):**
```bash
/ralph-loop "Process all files in /Needs_Action, move to /Done when complete" \
  --completion-promise "TASK_COMPLETE" \
  --max-iterations 10
```

## Key Patterns

### 1. Watcher Pattern
Lightweight Python scripts that continuously monitor external sources:
- Gmail Watcher (IMAP/API polling)
- WhatsApp Watcher (Playwright automation)
- Filesystem Watcher (watchdog library)

### 2. Human-in-the-Loop (HITL)
For sensitive actions, Claude writes approval request files instead of acting directly:
```
/Pending_Approval/PAYMENT_Client_A_2026-01-07.md
  → Human moves to /Approved
  → Orchestrator executes action via MCP
```

### 3. Ralph Wiggum Loop
A Stop hook pattern that keeps Claude iterating until tasks are complete by intercepting exit attempts.

### 4. Business Handover
Scheduled audits that generate "Monday Morning CEO Briefing" reports with:
- Revenue summaries
- Bottleneck analysis
- Proactive suggestions

## Security & Privacy

**Critical Rules:**
- Never store credentials in plain text or vault
- Use environment variables for API keys
- Implement dry-run mode for all actions
- Maintain audit logs for 90+ days
- Require approval for: payments >$100, new payees, bulk emails

**Recommended Structure:**
```bash
# .env (NEVER commit)
GMAIL_CLIENT_ID=your_client_id
BANK_API_TOKEN=your_token
DRY_RUN=true
```

## Testing Practices

1. **Development Mode:** Always start with `DRY_RUN=true`
2. **Sandbox Accounts:** Use test accounts for Gmail, banking
3. **Rate Limiting:** Implement max actions/hour during testing
4. **Watchdog Process:** Monitor and auto-restart failed watchers

## Common Commands

| Task | Command |
|------|---------|
| Start filesystem watcher | `python AI_Employee_Vault/scripts/filesystem_watcher.py` |
| Start orchestrator | `python AI_Employee_Vault/scripts/orchestrator.py` |
| Run verification | `python AI_Employee_Vault/scripts/verify_bronze.py` |
| Start browser MCP | `bash .qwen/skills/browsing-with-playwright/scripts/start-server.sh` |
| Stop browser MCP | `bash .qwen/skills/browsing-with-playwright/scripts/stop-server.sh` |
| Verify server | `python3 .qwen/skills/browsing-with-playwright/scripts/verify.py` |
| Navigate browser | `mcp-client.py call -u http://localhost:8808 -t browser_navigate -p '{"url": "..."}'` |
| Take screenshot | `mcp-client.py call -u http://localhost:8808 -t browser_take_screenshot -p '{}'` |
| Click element | `mcp-client.py call -u http://localhost:8808 -t browser_click -p '{"ref": "e42"}'` |

## Resources

- **Main Documentation:** `Personal AI Employee Hackathon 0_ Building Autonomous FTEs in 2026.md`
- **Playwright Tools:** `.qwen/skills/browsing-with-playwright/references/playwright-tools.md`
- **MCP Quickstart:** modelcontextprotocol.io/quickstart
- **Claude Code Docs:** agentfactory.panaversity.org/docs/AI-Tool-Landscape/claude-code-features-and-workflows

## Submission Requirements

- GitHub repository with README.md
- Demo video (5-10 minutes)
- Security disclosure document
- Tier declaration (Bronze/Silver/Gold/Platinum)
- Submit: https://forms.gle/JR9T1SJq5rmQyGkGA

## Judging Criteria

| Criterion | Weight |
|-----------|--------|
| Functionality | 30% |
| Innovation | 25% |
| Practicality | 20% |
| Security | 15% |
| Documentation | 10% |
