---
name: dependency-fp03-r17
description: |
  Provisional Skill: **Cut Openings After Extruding Walls**
---

### Provisional Skill: **Cut Openings After Extruding Walls**  
**Applicability**: When the target deliverable requires `walls_with_openings`, and `wall_solids` are already produced via `extrude_walls`, the missing step is `cut_openings` to create openings.  
**Observations**:  
- Trajectory R17 failed publication because `walls_with_openings` was absent from the inventory.  
- The sequence `extrude_walls` → `cut_openings` is critical, but `cut_openings` was omitted in the steps.  
- `resolve_door_positions` (which produces `door_positions`) is unrelated to openings in wall solids.  

**Untested Possibility**: Could `split_intersections` or `weld_endpoints` indirectly enable openings?  
**Evidence Rules Out**: No tool other than `cut_openings` produces `walls_with_openings`. The trajectory’s omission of this step directly caused the failure.  

**Alternative Explanations**:  
- If `door_positions` were used to infer openings, but `cut_openings` is explicitly required to execute the operation.  
- The `calibrate_mosaic` tool (producing `metric_mosaic`) is unused here and unrelated to the target.  

**Rule**: If `wall_solids` exist and `walls_with_openings` is required, `cut_openings` must be executed next.  
**Limitation**: This rule applies only when the workflow explicitly requires openings in walls, not for other tasks like floor slabs or room boundaries.
