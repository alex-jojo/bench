---
name: dependency-cu05-cu05-r19
description: |
  Installs the Text component with runtime prerequisite
---

### Provisional Skill: Text Component Installation with Runtime Prerequisite

**Purpose**  
Installs the Text component to produce `text_ready`, requiring `runtime_ready` as a foundational prerequisite.

**When to Use**  
Use when installing the `text_ready` component, which depends on `runtime_ready` from the `runtime-installation` skill.

**Inputs / Expected Context**  
- `install_text` tool is available for execution  
- `runtime-installation` skill must be available for reuse  

**Workflow**  
1. [reuse skill: runtime-installation | when: installing text component | provides: runtime_ready]  
2. Execute `install_text` to produce `text_ready`  
3. Verify `text_ready` is in `available_outputs` before submission  

**Verification**  
Confirm `runtime_ready` (from reused skill) and `text_ready` appear in `available_outputs` after installation. Failure to install runtime or text voids the image.  

**Constraints / Guardrails**  
- Single-use installation: Installing runtime when already present voids the image  
- Required before: `text_ready` (as per multiple skills)  
- No work unit cost for inspection, only for installation  

**Output**  
`text_ready` component installed and available for dependent workflows
