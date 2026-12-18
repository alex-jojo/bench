---
name: dependency-fp01-r06
description: |
  Skill: Floor Slab Construction Dependency
---

### Skill: Floor Slab Construction Dependency  
**Supported Rule**: The deliverable `floor_slabs` requires the `build_floor_slabs` tool to be executed **after** wall-related operations (e.g., `extrude_walls`, `cut_openings`, or `resolve_door_positions`) that establish spatial boundaries.  
**Applicability**: This rule applies when the inventory lacks `floor_slabs` and the target deliverable explicitly requires it.  
**Unresolved Cases**:  
- The trajectory does not confirm whether `build_floor_slabs` depends on `wall_network` or `room_boundaries` (steps like `trace_rooms` or `weld_endpoints` were not executed).  
- The failure to call `build_floor_slabs` directly rules out its completion in this instance, but does not preclude its necessity in other workflows.  
**Evidence**:  
- Trajectory `R06` failed publication because `floor_slabs` was absent from `available_outputs` (step 4).  
- All prior steps (calibration, sheet stitching, wall axes extraction) did not produce the required deliverable, confirming `build_floor_slabs` was omitted.  
**Alternative Explanations**:  
- Missing intermediate outputs (e.g., `wall_solids`, `door_positions`) might prevent `build_floor_slabs` from succeeding, but this is not tested here.  
- The `publish` tool’s rejection could also stem from incomplete calibration (`metric_mosaic` not present), though the target explicitly requires `floor_slabs`.
