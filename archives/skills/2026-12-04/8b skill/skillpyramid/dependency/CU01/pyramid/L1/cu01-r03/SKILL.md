---
name: dependency-cu01-cu01-r03
description: |
  Installs the `font_ready` component after ensuring the `runtime_ready` prerequisite is in place via a reusable runtime installation skill.
---

### Skill: Font Installation Sequence with Runtime Prerequisite

**Purpose**  
Installs the `font_ready` component after ensuring the `runtime_ready` prerequisite is in place via a reusable runtime installation skill.

**When to Use**  
- When installing `font_ready` after validating the `runtime_ready` prerequisite.  
- As part of workflows requiring `font_ready` with guaranteed runtime initialization.

**Inputs / Expected Context**  
- `starting_stock` must not include `runtime_ready` (supplier-locked prerequisite).  
- No conflicting dependencies (e.g., `runtime_ready` must not already be in `available_outputs`).  

**Workflow**  
1. [reuse skill: runtime-installation | when: runtime prerequisite | provides: runtime_ready]  
2. Execute `install_glyph` to produce `glyph_ready`.  
3. Execute `install_font` to produce `font_ready`.  
4. Verify `font_ready` is in `available_outputs` via `inspect`.  
5. Submit the work image for final validation.  

**Verification**  
- Confirm `runtime_ready` and `font_ready` are listed in `available_outputs` after installation.  
- Ensure no irreversible failures (e.g., `candidate_void`) occur during installation.  

**Constraints / Guardrails**  
- Single-use installation: Reinstalling `runtime` after `runtime_ready` is already present voids the image.  
- Mandatory prerequisite: Failure to install `runtime_ready` before `font_ready` results in voided candidates.  
- No resource constraints: This step consumes 1 work unit for runtime installation.  

**Output**  
- `font_ready`: Confirmed availability in `available_outputs` after successful installation.
