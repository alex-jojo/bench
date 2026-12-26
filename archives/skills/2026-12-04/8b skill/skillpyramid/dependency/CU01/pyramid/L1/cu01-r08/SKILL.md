---
name: dependency-cu01-cu01-r08
description: |
  Installs Layout component with mandatory runtime prerequisite
---

### Provisional Skill: Layout Installation Dependency  
**Purpose**  
Installs the Layout component after ensuring runtime readiness through the `runtime-installation` skill.

**When to Use**  
- When installing `layout_ready` as the target output.  
- When `runtime_ready` is not pre-installed in `starting_stock`.  

**Inputs / Expected Context**  
- `starting_stock` must not include `runtime_ready`.  
- No conflicting dependencies (e.g., `runtime_ready` must not already be in `available_outputs`).  

**Workflow**  
1. [reuse skill: runtime-installation | when: runtime_required | provides: runtime_ready]  
2. Execute `install_layout` to produce `layout_ready`.  
3. Verify `layout_ready` is in `available_outputs` via `inspect`.  
4. Proceed to install subsequent components (e.g., `glyph`, `font`, etc.) after confirming `runtime_ready` is available.  

**Verification**  
- Confirm `runtime_ready` is listed in `available_outputs` after installation.  
- Ensure `layout_ready` is available after installation.  
- No irreversible failures (e.g., `candidate_void`) occur during installation.  

**Constraints / Guardrails**  
- **Single-use installation**: Installing `runtime` again after `runtime_ready` is already present voids the image.  
- **Mandatory prerequisite**: Failure to install `runtime_ready` before dependent components results in voided candidates.  
- **No resource constraints**: This step consumes 1 work unit.  
- Independent installations (e.g., Raster, Preview) may be attempted but are not prerequisites for `layout_ready`.
