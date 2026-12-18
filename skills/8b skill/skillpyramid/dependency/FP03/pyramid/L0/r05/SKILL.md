---
name: dependency-fp03-r05
description: |
  Provisional Skill: Sequential Processing for Wall Openings
---

### Provisional Skill: Sequential Processing for Wall Openings  
**Supported Rule**: To produce `walls_with_openings`, the sequence `extrude_walls → resolve_door_positions → cut_openings` is required.  
- **Applicability**: This order ensures wall solids (`wall_solids`) are generated first, enabling door positions (`door_positions`) to be resolved against them. Subsequently, `cut_openings` uses both `wall_solids` and `door_positions` to create the final output.  
- **Observations**:  
  - Trajectory R05 successfully completes the task by following this sequence, with no irreversible failures.  
  - `walls_with_openings` is only generated after `cut_openings` (Step 4), which depends on prior steps.  
- **Unresolved Cases**:  
  - Alternative paths (e.g., using `trace_rooms` or `split_intersections` earlier) may exist but are not tested here.  
  - The dependency of `resolve_door_positions` on `wall_solids` is implicit but not explicitly ruled out by the evidence.  
- **Excluded Possibility**: Directly using `wall_footprints` or `wall_network` without `wall_solids` would fail, as `cut_openings` requires fully extruded walls.  

**Citation**: Trajectory R05 (Steps 1–4) validates this sequence as functional under the recorded conditions.
