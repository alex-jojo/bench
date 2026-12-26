---
name: dependency-fp03-r07
description: |
  Provisional Skill: Floor Slab Construction Dependency
---

### Provisional Skill: Floor Slab Construction Dependency  
**Supported Rule**: To deliver floor slabs (`floor_slabs`), the `build_floor_slabs` tool must be executed **after** `stitch_sheets` and `extract_wall_axes` to ensure wall axes and assembled plans are available.  
**Applicability**: This rule applies when the required output `floor_slabs` is missing from the inventory, and the trajectory includes `stitch_sheets` and `extract_wall_axes` but not `build_floor_slabs`.  
**Unresolved Case**: The trajectory (R07) failed to produce `floor_slabs`, rejecting publication. While `build_floor_slabs` is logically necessary, its dependency on prior steps (e.g., `extrude_walls` or `resolve_door_positions`) remains untested here.  
**Observations**:  
- Trajectory R07 completed `stitch_sheets` (step 2) and `extract_wall_axes` (step 3) but skipped `build_floor_slabs`.  
- The final `publish` action failed due to absence of `floor_slabs` (confirmed by `available_outputs` in step 4).  
**Alternative Explanations**:  
1. Missing intermediate steps (e.g., `extrude_walls` to generate wall solids).  
2. Incorrect ordering of operations (e.g., `build_floor_slabs` might require `weld_endpoints` or `split_intersections` first).  
**Citation**: Trajectory R07 (FP03) demonstrates that `build_floor_slabs` is required but untested for dependency on other tools.
