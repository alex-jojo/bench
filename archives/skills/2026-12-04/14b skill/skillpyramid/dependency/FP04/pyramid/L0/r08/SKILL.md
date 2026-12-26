---
name: dependency-fp04-r08
description: |
  Provisional Skill: **Extrude Walls Before Resolving Door Positions**
---

### Provisional Skill: **Extrude Walls Before Resolving Door Positions**

**Supported Rules:**  
- To produce `walls_with_openings`, **`extrude_walls` must precede `resolve_door_positions`**.  
  - *Evidence:* Trajectory R08 failed at step 6 when `resolve_door_positions` was called without prior `wall_solids` (produced by `extrude_walls`). The attempt voided the candidate, confirming that `resolve_door_positions` depends on wall geometry derived from `extrude_walls`.  
- **`stitch_sheets` → `calibrate_mosaic` → `extract_wall_axes` → `split_intersections` → `weld_endpoints`** is a valid sequence to prepare wall networks, but **`extrude_walls` is required before resolving door positions**.  

**Applicability:**  
- This rule applies when the deliverable requires `walls_with_openings`, which depends on both `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`).  
- The failure in R08 demonstrates that `resolve_door_positions` cannot be executed without first generating `wall_solids`.  

**Unresolved Cases:**  
- Alternative paths (e.g., using `build_wall_footprints` instead of `extrude_walls`) are untested in this instance.  
- Whether `build_wall_footprints` could substitute for `extrude_walls` in this workflow remains unknown.  

**Observations from R08:**  
- `resolve_door_positions` failed when invoked after `weld_endpoints` but before `extrude_walls`.  
- The inventory at step 6 lacked `wall_solids`, which is necessary for positioning doors in model coordinates.  

**Conclusion:**  
To avoid candidate voiding, **`extrude_walls` must be executed before `resolve_door_positions`** when preparing `walls_with_openings`.
