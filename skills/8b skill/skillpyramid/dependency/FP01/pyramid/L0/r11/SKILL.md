---
name: dependency-fp01-r11
description: |
  Provisional Skill: Wall Openings Require Calibration and Extrusion
---

### Provisional Skill: Wall Openings Require Calibration and Extrusion  
**Supported Rules**:  
1. **Calibration is prerequisite**: Calibrating fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) and stitching them (`stitch_sheets`) establishes a unified coordinate system necessary for subsequent operations.  
2. **Extrusion precedes openings**: To produce `walls_with_openings`, wall solids (`wall_solids`) must first be generated via `extrude_walls`. This step is missing in the trajectory.  
3. **Door positioning is critical**: `resolve_door_positions` must be executed before `cut_openings` to define openings in model coordinates.  

**Applicability**:  
- **Valid in this case**: The trajectory successfully calibrates and stitches sheets but skips extrusion and door resolution, directly causing the publication rejection.  
- **Untested possibility**: Could `cut_openings` operate without explicit door positions? The evidence rules this out here, as the missing `door_positions` (required input for `cut_openings`) invalidates the step.  

**Unresolved Cases**:  
- If `wall_solids` are already present from prior steps (not observed here), `cut_openings` might proceed without extrusion. However, this scenario is not validated in the trajectory.  
- The role of `trace_rooms` or `extract_wall_axes` in enabling openings is untested.  

**Citation**: Trajectory R11 (FP01) demonstrates failure due to absence of `extrude_walls` and `resolve_door_positions`, confirming that calibration alone is insufficient.
