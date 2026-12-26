---
name: dependency-cu01-cu01-r07
description: |
  Installs the `layout_ready` component after verifying all required prerequisites, including runtime initialization through a reusable dependency
---

### Skill: Layout Installation Dependency Sequence  

**Purpose**  
Installs the `layout_ready` component after verifying all required prerequisites, including runtime initialization through a reusable dependency.

**When to Use**  
- When installing `layout_ready` after ensuring `runtime_ready`, `glyph_ready`, `font_ready`, and `text_ready` are available.  
- As part of workflows requiring layout installation with validated dependencies.  

**Inputs / Expected Context**  
- `starting_stock` must not include `layout_ready` (supplier-locked).  
- `runtime_ready` must be installed via the `runtime-installation` skill before proceeding.  

**Workflow**  
1. [reuse skill: runtime-installation | when: installing layout dependencies | provides: runtime_ready]  
2. Execute `install_glyph` to produce `glyph_ready`.  
3. Execute `install_font` to produce `font_ready`.  
4. Execute `install_text` to produce `text_ready`.  
5. Execute `install_layout` to produce `layout_ready`.  
6. Verify `layout_ready` is in `available_outputs` via `inspect`.  
7. Proceed to `submit_installation` after confirming all required outputs are available.  

**Verification**  
- Confirm `runtime_ready` is present via `inspect` before proceeding.  
- Ensure `layout_ready` appears in `available_outputs` after installation.  
- Validate no irreversible failures (e.g., `candidate_void`) occur during dependency steps.  

**Constraints / Guardrails**  
- Single-use installation: Reinstalling `runtime` after `runtime_ready` is already present voids the image.  
- Mandatory prerequisites: Skipping `runtime_installation` or any dependency step results in voided candidates.  
- No resource constraints: This step consumes 1 work unit per installation.  

**Output**  
- `layout_ready`: Confirmed availability in `available_outputs` after successful dependency chain completion.
