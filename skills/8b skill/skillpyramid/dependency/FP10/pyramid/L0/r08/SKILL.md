---
name: dependency-fp10-r08
description: |
  Provisional Skill: Wall Openings Require Extrusion and Door Positioning
---

### Provisional Skill: Wall Openings Require Extrusion and Door Positioning  

**Supported Rules**:  
1. **Extrude Walls First**: To produce `walls_with_openings`, wall solids (`wall_solids`) must be generated via `extrude_walls` before cutting openings.  
2. **Door Position Resolution**: `resolve_door_positions` is required to determine opening locations, as `cut_openings` depends on `door_positions`.  
3. **Avoid Unnecessary Steps**: `build_wall_footprints` is not required if `wall_network` (from `weld_endpoints`) is already available, as it was in this case.  

**Applicability**:  
- This rule applies when `wall_network` exists and `walls_with_openings` is the target output.  
- It is invalid if wall footprints are explicitly needed for downstream operations (e.g., specific design constraints).  

**Unresolved Cases**:  
- If `wall_network` is incomplete or missing, `build_wall_footprints` might be necessary.  
- Alternative paths could involve `trace_rooms` or `calibrate_mosaic` if alignment issues arise.  

**Evidence**:  
- Trajectory R08 failed at `build_wall_footprints` (step 6), indicating it was unnecessary.  
- `walls_with_openings` was never produced, likely due to missing `extrude_walls` and `resolve_door_positions` steps.  

**Caveats**:  
- A single failure does not confirm `build_wall_footprints` is always redundant.  
- `wall_network` must be fully formed and validated before skipping `build_wall_footprints`.  

**Citation**: Trajectory R08 (FP10) demonstrates that `build_wall_footprints` was voided, while `walls_with_openings` remained unproduced due to missing dependencies.
