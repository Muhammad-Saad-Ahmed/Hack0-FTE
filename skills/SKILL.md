---
name: ai-employee-bronze
description: |
  AI Employee Bronze Tier skills for managing personal and business affairs.
  Provides file-based task management, dashboard updates, and workflow orchestration
  using Obsidian vault as the central memory and interface.
---

# AI Employee Skills - Bronze Tier

## Overview

This skill set enables Claude Code to function as a Personal AI Employee with the following capabilities:

1. **File Processing** - Read and process files from the Needs_Action folder
2. **Plan Creation** - Generate actionable plans with checkboxes
3. **Dashboard Management** - Update the central Dashboard.md
4. **Approval Workflow** - Create and manage approval requests
5. **Task Completion** - Move processed items to Done folder

---

## Skill: Process Inbox Files

**Purpose:** Process new files dropped in the Inbox/Needs_Action folder.

**Usage:**
```
Process all files in /Needs_Action folder. For each file:
1. Read and understand the content
2. Determine the type of action needed
3. Create a plan in /Plans folder
4. Update Dashboard.md
```

**Expected Output:**
- Plan files created in `/Plans/`
- Dashboard.md updated with current status
- Files moved to appropriate folders

---

## Skill: Create Action Plan

**Purpose:** Generate structured action plans for complex tasks.

**Template:**
```markdown
---
created: {{timestamp}}
status: pending
type: {{task_type}}
---

# Plan: {{task_name}}

## Objective
{{clear_statement_of_what_needs_to_be_done}}

## Steps
- [ ] Step 1
- [ ] Step 2
- [ ] Step 3

## Approval Required
{{yes/no and details}}

## Notes
{{any relevant context}}
```

---

## Skill: Update Dashboard

**Purpose:** Keep the Dashboard.md current with system status.

**Actions:**
1. Count items in Needs_Action folder
2. Count pending approvals
3. Count completed tasks today
4. Update status indicators
5. Add recent activity entries

---

## Skill: Request Approval

**Purpose:** Create approval request files for sensitive actions.

**Template:**
```markdown
---
type: approval_request
action: {{action_type}}
created: {{timestamp}}
expires: {{expiry_timestamp}}
status: pending
---

# Approval Required

## Action Details
- **Action:** {{description}}
- **Reason:** {{why_this_is_needed}}

## To Approve
Move this file to /Approved folder.

## To Reject
Move this file to /Rejected folder.
```

---

## Skill: Process File Drop

**Purpose:** Handle files dropped in the Inbox folder.

**Workflow:**
1. Detect new file in `/Inbox/`
2. Read file contents
3. Determine file type and required action
4. Create metadata file if needed
5. Move to appropriate folder or create action plan

---

## Skill: Daily Summary

**Purpose:** Generate daily activity summary.

**Output:**
```markdown
# Daily Summary - {{date}}

## Today's Activity
- Files processed: {{count}}
- Actions taken: {{count}}
- Approvals requested: {{count}}

## Pending Items
{{list_of_pending_items}}

## Tomorrow's Priorities
{{suggested_priorities}}
```

---

## Rules of Engagement

Always follow these rules when executing skills:

1. **Read Company_Handbook.md first** - Understand the operating rules
2. **Check approval thresholds** - Never auto-approve sensitive actions
3. **Log all actions** - Update Dashboard.md after each action
4. **Ask when uncertain** - Create approval request if unsure
5. **Preserve data** - Never delete without explicit instruction

---

## File Operations Reference

| Operation | Source | Destination | When |
|-----------|--------|-------------|------|
| New file detected | User drop | /Inbox/ | Automatic |
| Needs processing | /Inbox/ | /Needs_Action/ | Auto or manual |
| Plan created | - | /Plans/ | When action needed |
| Approval needed | - | /Pending_Approval/ | For sensitive actions |
| Task complete | /Needs_Action/ | /Done/ | After processing |
| Approved | /Pending_Approval/ | /Approved/ | User moved |
| Rejected | /Pending_Approval/ | /Rejected/ | User moved |

---

## Error Handling

When errors occur:

1. **File not found:** Log error, continue with other files
2. **Permission denied:** Create approval request for manual handling
3. **Uncertain action:** Create approval request with options
4. **System error:** Log to /Logs/error_{{timestamp}}.md

---

*AI Employee v0.1 - Bronze Tier*
