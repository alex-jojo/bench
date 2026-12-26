---
name: dependency-cu05-cu05-r16
description: |
  Skill: Sequential Component Installation for Raster Readiness with Runtime Prerequisite
---

### Skill: Sequential Component Installation for Raster Readiness with Runtime Prerequisite  
**Supported Rules**:  
1. [reuse skill: runtime-installation | when: installing runtime | provides: runtime_ready]  
2. **Dependency Order**: Install components in the sequence `glyph → font → text → layout → raster` to ensure prerequisites are met for each step.  
3. **Prerequisite Validation**: Installing `preview` fails if dependencies (e.g., `layout` or `text`) are not explicitly confirmed.  
4. **Resource Management**: Each installation consumes 1 work unit, reducing remaining calls. Installing six components (`runtime`, `glyph`, `font`, `text`, `layout`, `raster`) uses 6 units.  

**Unresolved Cases**:  
- **Preview Dependency**: The failure to install `preview` suggests missing prerequisites, but the exact dependency chain is unclear.  
- **Task Scope**: The trajectory achieves `raster_ready` but does not confirm if `preview` or other components are required for the final deliverable.  

**Observations**:  
- `raster_ready` was successfully installed after `layout_ready`, confirming the sequence’s validity for the target output.  
- The failure in Step 6 does not invalidate prior steps, as the image was not voided until the final submission.  

**Alternative Explanations**:  
- The `preview` failure might stem from an unmet dependency (e.g., `pdf_ready` or `print_ready`), which were not installed in this trajectory.  
- The task’s success hinges solely on `raster_ready`, making the failure to install `preview` irrelevant to the primary objective.

### Inputs / Expected Context
- `starting_stock` contains no `runtime_ready` (as confirmed by skills requiring its installation)
- No prior `runtime` installation in `available_outputs`

### Workflow
1. [reuse skill: runtime-installation | when: installing runtime | provides: runtime_ready]
2. Execute `install_glyph` to produce `glyph_ready`
3. Execute `install_font` to produce `font_ready`
4. Execute `install_text` to produce `text_ready`
5. Execute `install_layout` to produce `layout_ready`
6. Execute `install_raster` to produce `raster_ready`

### Verification
Confirm `runtime_ready` appears in `available_outputs` after the reuse reference. Verify `raster_ready` is available after the final installation step. Failure to install runtime voids the image (per skill r05 evidence).

### Constraints / Guardrails
- Single-use installation: Installing runtime when already present voids the image
- Required before: `glyph`, `export`, `layout`, `pdf`, `print`, `raster`, `screen`, `text` (as per multiple skills)
- No work unit cost for inspection, only for installation
- Prerequisite: `runtime_ready` must be installed before any component installation

### Output
`raster_ready` component installed and available for dependent workflows
