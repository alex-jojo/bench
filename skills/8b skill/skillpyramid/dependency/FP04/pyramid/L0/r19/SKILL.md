---
name: dependency-fp04-r19
description: |
  Skill: Sequential Processing for Wall Openings
---

### Skill: Sequential Processing for Wall Openings  
**Supported Rule**: If the starting inventory includes `wall_network` and `wall_axes`, then `extrude_walls` must precede `resolve_door_positions`, which must precede `cut_openings` to produce `walls_with_openings`.  

**Applicability**: Valid when the starting stock contains `assembled_plan`, `metric_mosaic`, `room_boundaries`, `source_sheets`, `split_axes`, `wall_axes`, and `wall_network`.  

**Observations**:  
- Trajectory R19 successfully produced `walls_with_openings` by following this sequence, confirming the necessity of `extrude_walls` (step 2) and `resolve_door_positions` (step 3) as prerequisites for `cut_openings` (step 4).  
- The inventory after step 2 included `wall_solids`, which is required for `cut_openings`.  

**Unresolved Cases**:  
- If `wall_network` or `wall_axes` were missing from the starting stock, alternative steps (e.g., `extract_wall_axes` or `weld_endpoints`) might be needed, but this is untested.  
- The order of `build_wall_footprints` (step 1) and `extrude_walls` (step 2) is not critical to the final outcome, as both were included in the starting stock.  

**Citation**: Trajectory R19 (steps 2–4) validates the dependency chain between `extrude_walls`, `resolve_door_positions`, and `cut_openings`.
