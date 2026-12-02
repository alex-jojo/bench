---
name: dependency-cu01-cu01-r12
description: |
  Skill: Preview Installation Prerequisites with Runtime Dependency
---

### Skill: Preview Installation Prerequisites with Runtime Dependency  
**Purpose**  
Installs required prerequisites for `preview_ready`, including mandatory `runtime_ready` via delegation, before attempting `install_preview`.

**When to Use**  
- When installing `preview_ready` as a target output.  
- After ensuring `runtime_ready` is installed via `runtime-installation`.  

**Inputs / Expected Context**  
- `starting_stock` must not include `runtime_ready` (supplier-locked).  
- No conflicting dependencies (e.g., `runtime_ready` must not already be in `available_outputs`).  

**Workflow**  
1. [reuse skill: runtime-installation | when: install runtime | provides: runtime_ready]  
2. Execute `install_font`, `install_glyph`, and `install_text` to produce `font_ready`, `glyph_ready`, and `text_ready`.  
3. Attempt `install_preview` and verify `preview_ready` is generated.  
4. Confirm all prerequisites (e.g., `layout_ready`, `raster_ready`) are met before finalizing.  

**Verification**  
- Confirm `runtime_ready` is listed in `available_outputs` after delegation.  
- Ensure `preview_ready` is generated without `missing_processing_prerequisite` errors.  

**Constraints / Guardrails**  
- Single-use installation: Reinstalling `runtime` after `runtime_ready` is present voids the image.  
- Mandatory prerequisite: `runtime_ready` must be installed before `preview_ready` attempts.  
- No resource constraints: Consumes 1 work unit for `runtime-installation`.  

**Output**  
- `preview_ready`: Confirmed availability in `available_outputs` after successful prerequisite fulfillment.
