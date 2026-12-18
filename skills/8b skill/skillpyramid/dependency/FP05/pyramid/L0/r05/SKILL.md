---
name: dependency-fp05-r05
description: |
  Provisional Skill: **Resolving Door Positions Requires Explicit Tool Use**
---

### Provisional Skill: **Resolving Door Positions Requires Explicit Tool Use**

**Supported Rules:**  
1. **Door positions are a required output** for the deliverable, and their absence invalidates publication (observed in trajectory R05, where `publish` failed due to missing `door_positions`).  
2. **`resolve_door_positions` is the sole tool** producing `door_positions`, which is not generated in the trajectory (steps 1–4 use `calibrate_east_sheet`, `stitch_sheets`, `extract_wall_axes`, and `split_intersections`, none of which create `door_positions`).  

**Applicability:**  
This skill applies when the target output (`door_positions`) is not present in the starting stock or derived from earlier steps. It rules out relying on indirect methods (e.g., `wall_solids` or `wall_network`) to infer door positions.  

**Unresolved Cases:**  
- **Untested possibility:** Could `trace_rooms` or `cut_openings` implicitly generate door positions? The evidence does not address this, as these tools are not used in the trajectory.  
- **Ruled out:** The trajectory’s steps (up to `split_intersections`) do not produce `door_positions`, confirming that `resolve_door_positions` must be explicitly called.  

**Citation:** Trajectory R05’s failed publication (step 5) establishes that `door_positions` is required but absent, necessitating the use of `resolve_door_positions` in future workflows.
