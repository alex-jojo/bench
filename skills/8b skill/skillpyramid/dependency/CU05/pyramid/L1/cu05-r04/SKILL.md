---
name: dependency-cu05-cu05-r04
description: |
  Installs the `font_ready` component using a standardized core component installation sequence
---

### Font Installation Dependency

**Purpose**  
Installs the `font_ready` component using a standardized sequence of foundational component installations.

**When to Use**  
When `runtime_ready` is available and no prior installations have invalidated the image.

**Inputs / Expected Context**  
- `runtime_ready` must be available from starting stock  
- No prior installations of glyph, font, or text  

**Workflow**  
1. [reuse skill: core-component-installation | when: runtime_ready | provides: sequential installation]  
2. Confirm `font_ready` is available in `available_outputs`  
3. Proceed with task-specific workflows requiring font compatibility  

**Verification**  
Check that `font_ready` appears in `available_outputs` after core component sequence completes.

**Constraints / Guardrails**  
- Must follow core component sequence for dependency satisfaction  
- Installing any component out of sequence voids the image  
- Each installation consumes 1 work unit  

**Output**  
Provides `font_ready` as the final output, satisfying prerequisites for downstream workflows
