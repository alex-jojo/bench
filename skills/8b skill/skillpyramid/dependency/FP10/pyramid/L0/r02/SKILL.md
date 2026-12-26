---
name: dependency-fp10-r02
description: |
  Skill: Wall Openings Require Explicit Cutting
---

### Skill: Wall Openings Require Explicit Cutting  
**Supported Rule**: To deliver walls with scheduled openings, the `cut_openings` tool must be executed after resolving door positions (`resolve_door_positions`) and extruding walls (`extrude_walls`).  
**Applicability**: This rule applies when the target output is `walls_with_openings` and the inventory includes `door_positions`, `wall_solids`, and no `walls_with_openings`.  
**Observations**:  
- Trajectory R02 failed to produce `walls_with_openings` despite completing steps like `resolve_door_positions` and `extrude_walls`. The final inventory lacked `walls_with_openings`, indicating the missing `cut_openings` step.  
- The `cut_openings` tool is uniquely required to create the output, as no other tool produces it.  
**Unresolved Case**: If `cut_openings` is omitted, the process cannot generate the required deliverable. However, this does not rule out alternative workflows (e.g., using `split_intersections` or `weld_endpoints` to modify walls), though such paths are not tested here.  
**Citation**: Trajectory R02 (FP10) demonstrates the necessity of `cut_openings` for the target output.
