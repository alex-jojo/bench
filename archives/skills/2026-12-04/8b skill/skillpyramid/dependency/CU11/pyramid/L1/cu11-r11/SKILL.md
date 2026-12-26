---
name: dependency-cu11-cu11-r11
description: |
  Installs preview_ready after verifying runtime_ready is available, ensuring prerequisite compliance
---

### Provisional Skill: Preview Installation with Runtime Prerequisite  
**Purpose**  
Install `preview_ready` after verifying `runtime_ready` is available, ensuring prerequisite compliance.  

**When to Use**  
When `preview_ready` is the required output and `runtime_ready` must be installed first.  

**Inputs / Expected Context**  
- `runtime_ready` must be installed before this skill can execute.  
- No other components are required for this specific workflow.  

**Workflow**  
1. [reuse skill: install-runtime | when: runtime_ready needed | provides: runtime readiness]  
2. Use the `install_preview` tool to install the locked Preview component on the work image.  
3. Confirm `preview_ready` is added to `available_outputs` via inspection.  

**Verification**  
Check that both `runtime_ready` and `preview_ready` appear in `available_outputs` after execution.  

**Constraints / Guardrails**  
- **Prerequisite Enforcement:** Must be used only when `runtime_ready` is uninstalled or missing.  
- **Single-Use:** Installing `preview_ready` when it is already present or with missing prerequisites voids the image.  
- **Scope Limitation:** This skill is strictly for `preview_ready` and does not handle other components like `export_ready` or `print_ready`.  

**Output**  
`preview_ready` is produced, satisfying the work order's goal when `runtime_ready` is already installed.
