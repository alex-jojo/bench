---
name: dependency-cu06-cu06-r04
description: |
  Font installation with prerequisite validation delegation
---

### Provisional Skill: Font Installation Dependency and Prerequisite Constraints

**Purpose**  
Installs the `font_ready` component using delegated prerequisite validation and sequential installation logic from a shared atomic skill.

**When to Use**  
When installing `font_ready` after confirming `runtime_ready` is available in starting stock, with no conflicting prerequisites.

**Inputs / Expected Context**  
- `available_outputs` containing `runtime_ready` from starting stock  
- `starting_stock` with pre-installed `runtime_ready`  
- `work_units` sufficient for installation steps  

**Workflow**  
1. [reuse skill: prerequisite-validation-installation | when: font installation | provides: prerequisite check and sequential install]  
2. Execute `install_font` tool to produce `font_ready`  
3. Verify `font_ready` appears in `available_outputs`  

**Verification**  
- Confirm `font_ready` is in `available_outputs` after installation  
- Ensure no prerequisite validation failures occurred via delegated checks  

**Constraints / Guardrails**  
- Requires `runtime_ready` in starting stock  
- Cannot install if prerequisite validation fails  
- Work units are consumed during installation  

**Output**  
- `font_ready` component installed in `available_outputs`  
- Validated dependency chain ensuring no irreversible failures
