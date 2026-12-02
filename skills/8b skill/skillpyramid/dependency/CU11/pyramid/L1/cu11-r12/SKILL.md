---
name: dependency-cu11-cu11-r12
description: |
  Installs layout_ready after ensuring runtime_ready via install-runtime
---

### Provisional Skill: Preview Installation Dependency with Runtime Prerequisite  
**Supported Rule:** Installing the `preview_ready` component requires the `layout_ready` component to be installed first, which in turn depends on `runtime_ready`.  
**Applicability:** This rule applies when the target output is `preview_ready` and the available outputs do not include `layout_ready` or `runtime_ready`.  

### Workflow
1. [reuse skill: install-runtime | when: runtime_ready not available | provides: runtime_ready]  
2. Use the `install_layout` tool to install the locked Layout component on the work image.  
3. Confirm `layout_ready` is added to `available_outputs` via inspection.  
4. Proceed with installing `preview_ready` only after `layout_ready` is confirmed.  

### Verification
Check that `runtime_ready` and `layout_ready` appear in `available_outputs` after installation. This confirms the prerequisites are met for `preview_ready`.  

### Constraints / Guardrails
- **Single-Use:** Installing `runtime_ready` or `layout_ready` when they are already present or with missing prerequisites voids the image.  
- **Prerequisite Enforcement:** Must install `runtime_ready` before `layout_ready`, and `layout_ready` before `preview_ready`, to avoid irreversible failures.  
- **No Overlap:** This skill is strictly for installing `layout_ready` and `runtime_ready` dependencies, not for other components.
