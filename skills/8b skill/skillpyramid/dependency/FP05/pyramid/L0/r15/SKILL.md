---
name: dependency-fp05-r15
description: |
  Skill: Resolving Door Positions Requires Explicit Tool Use
---

### Skill: Resolving Door Positions Requires Explicit Tool Use  
**Supported Rules**:  
- The `resolve_door_positions` tool is necessary to produce `door_positions`, the required deliverable for this work order.  
- The trajectory’s failure to include this tool in its steps (despite valid intermediate outputs like `wall_network` and `split_axes`) rules out the possibility that earlier steps alone suffice to derive door positions.  

**Observations**:  
- The trajectory’s final `publish` step failed because `door_positions` was absent from the inventory, despite completing steps like `split_intersections`, `weld_endpoints`, and `build_wall_footprints`.  
- The `resolve_door_positions` tool, which directly produces `door_positions`, was not invoked in this instance.  

**Unresolved Cases**:  
- Alternative explanations (e.g., using `calibrate_mosaic` or `trace_rooms` to infer door positions) remain untested.  
- The absence of `door_positions` does not definitively prove that `resolve_door_positions` is always required, but this case demonstrates its necessity for the specific deliverable.  

**Citation**: Trajectory `R15` (FP05) confirms that omitting `resolve_door_positions` leads to publication rejection, establishing its critical role in this context.
