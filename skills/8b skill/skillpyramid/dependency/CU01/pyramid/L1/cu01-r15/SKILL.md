---
name: dependency-cu01-cu01-r15
description: |
  Skill: Sequential Installation for Raster Readiness with Runtime Prerequisite
---

### Skill: Sequential Installation for Raster Readiness with Runtime Prerequisite  
**Purpose**  
Installs `raster_ready` by first ensuring `runtime_ready` is installed via a reusable prerequisite skill, then installing `glyph_ready` and `raster_ready` in sequence.

**When to Use**  
- When `raster_ready` must be installed with `runtime_ready` as a mandatory prerequisite.  
- After confirming `runtime_ready` is not already available in `available_outputs`.  

**Inputs / Expected Context**  
- `starting_stock` must not include `runtime_ready` or `glyph_ready`.  
- No pre-existing `raster_ready` in `available_outputs`.  

**Workflow**  
1. [reuse skill: runtime-installation | when: runtime prerequisite | provides: runtime_ready]  
2. Execute `install_glyph` to produce `glyph_ready`.  
3. Execute `install_raster` to produce `raster_ready`.  

**Verification**  
- Confirm `runtime_ready` is in `available_outputs` after step 1.  
- Ensure `glyph_ready` and `raster_ready` are available after steps 2 and 3.  
- Validate no irreversible failures (e.g., `candidate_void`) occurred during installation.  

**Constraints / Guardrails**  
- Single-use installation: Reinstalling `runtime` or `glyph` after they are ready voids the image.  
- Mandatory prerequisite: `runtime_ready` must be installed before `glyph_ready` and `raster_ready`.  
- Work unit cost: 3 units (1 for `runtime-installation`, 1 for `install_glyph`, 1 for `install_raster`).  

**Output**  
- `raster_ready`: Confirmed availability in `available_outputs` after successful installation sequence.
