---
name: dependency-fp04-r19
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory establishes that the required output `walls_with_openings` is achieved by sequentially executing `build_wall_footprints`, `extrude_walls`, `resolve_door_positions`, and `cut_openings`. These steps are necessary because:  
- `build_wall_footprints` and `extrude_walls` generate foundational wall structures (`wall_footprints`, `wall_solids`).  
- `resolve_door_positions` locates openings in model coordinates, enabling `cut_openings` to modify wall solids into the final output.  

**Observed Rules:**  
1. **Order Dependency:** `cut_openings` requires `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`).  
2. **Single-Use Processing:** Repeating steps (e.g., `extrude_walls` after `wall_solids` is already present) voids the candidate.  
3. **Publish Finality:** `publish` is only valid when `walls_with_openings` is confirmed in `available_outputs`.  

**Untested Possibilities:**  
- Could `cut_openings` alternatively use `wall_network` (from `weld_endpoints`) instead of `wall_solids`? The trajectory does not test this path.  
- Could `resolve_door_positions` be skipped if `split_axes` (from `split_intersections`) directly defines openings? The evidence does not rule this out.  

**Unresolved Cases:**  
- The role of `stitch_sheets` or `calibrate_mosaic` in defining the coordinate system for `resolve_door_positions` is not explicitly addressed in the trajectory.  
- Whether `trace_rooms` (which produces `room_boundaries`) influences the placement of openings remains unverified.  

**Applicability:**  
This skill applies to work orders requiring wall modifications with scheduled openings, provided starting stock includes `wall_axes`, `split_axes`, and `wall_network`.
