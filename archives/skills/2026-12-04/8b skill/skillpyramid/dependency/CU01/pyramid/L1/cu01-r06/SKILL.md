---
name: dependency-cu01-cu01-r06
description: |
  Installs the `glyph_ready` component after ensuring `runtime_ready` is available via a prerequisite runtime installation.
---

### Skill: Glyph Installation with Runtime Prerequisite  
**Purpose**  
Installs the `glyph_ready` component after ensuring `runtime_ready` is available via a prerequisite runtime installation.

**When to Use**  
- When installing `glyph_ready` and other components that depend on `runtime_ready`.  
- After confirming `runtime_ready` is in `available_outputs` through a prior installation.  

**Inputs / Expected Context**  
- `starting_stock` must not include `runtime_ready` (as it is supplier-locked and requires explicit installation).  
- No conflicting dependencies (e.g., `runtime_ready` must not already be in `available_outputs`).  

**Workflow**  
1. [reuse skill: runtime-installation | when: install runtime | provides: runtime_ready]  
2. Execute `install_glyph` to produce `glyph_ready`.  
3. Verify `glyph_ready` is in `available_outputs` via `inspect`.  
4. Proceed to install subsequent components (e.g., `raster_ready`, `font_ready`) after confirming `runtime_ready` and `glyph_ready` are available.  

**Verification**  
- Confirm `runtime_ready` and `glyph_ready` are listed in `available_outputs` after installation.  
- Ensure no irreversible failures (e.g., `candidate_void`) occur during installation.  

**Constraints / Guardrails**  
- Single-use installation: Installing `runtime` again after `runtime_ready` is already present voids the image.  
- Mandatory prerequisite: Failure to install `runtime_ready` before dependent components results in voided candidates.  
- No resource constraints: This step consumes 1 work unit.  

**Output**  
- `glyph_ready`: Confirmed availability in `available_outputs` after successful installation.  
- `runtime_ready`: Confirmed availability in `available_outputs` via prerequisite installation.
