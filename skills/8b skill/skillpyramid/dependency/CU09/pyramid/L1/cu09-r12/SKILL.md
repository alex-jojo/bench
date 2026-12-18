---
name: dependency-cu09-cu09-r12
description: |
  Skill: Preview Installation Prerequisites using shared validation
---

### Skill: Preview Installation Prerequisites  
**Purpose**  
Ensures `preview_ready` installation prerequisites are validated via the shared `validate-component-prerequisites` skill before proceeding, preventing irreversible failures.

**When to Use**  
Before installing `preview_ready` when dependencies are not explicitly listed in starting stock or earlier steps.

**Inputs / Expected Context**  
- `available_outputs`: List of currently installed components.  
- `required_prerequisites`: Explicitly defined dependencies for `preview_ready` (e.g., `layout_ready`, `export_ready`).  

**Workflow**  
1. [reuse skill: validate-component-prerequisites | when: install_preview | provides: preview_ready]  
2. Proceed with `install_preview` only if prerequisites are confirmed valid.  

**Verification**  
Confirm `validate-component-prerequisites` successfully verifies dependencies before installation. A failed validation triggers an immediate void.  

**Constraints / Guardrails**  
- Relies on explicit prerequisite definitions in `required_prerequisites`.  
- Cannot validate implicit or unlisted dependencies; must be defined upfront.  
- Ensures consistency with shared validation logic across workflows.  

**Output**  
- Confirms prerequisite availability or voids the image if dependencies are missing.
