---
name: dependency-fp01-r05
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The sequence of tools `build_wall_footprints`, `extrude_walls`, `resolve_door_positions`, and `cut_openings` reliably produces `walls_with_openings` when applied in order, given the starting stock includes `assembled_plan`, `split_axes`, `wall_axes`, and `wall_network`.  

**Observed Conditions:**  
- `build_wall_footprints` and `extrude_walls` are prerequisite steps for `cut_openings`, as their outputs (`wall_footprints`, `wall_solids`) are required for wall modeling.  
- `resolve_door_positions` is necessary to locate openings before cutting, as its output (`door_positions`) is a direct input to `cut_openings`.  
- The final `publish` action confirms `walls_with_openings` is in the confirmed inventory, satisfying the work order’s target.  

**Tested vs. Ruled-Out Possibilities:**  
- **Tested:** `cut_openings` is the only tool that produces `walls_with_openings`, ruling out alternatives like `split_intersections` or `weld_endpoints`.  
- **Ruled-Out:** Reusing `wall_solids` without `resolve_door_positions` would fail to account for scheduled openings, as evidenced by the necessity of `door_positions` as an intermediate step.  

**Alternative Explanations:**  
- The starting stock’s `assembled_plan` might have been used in unrecorded steps, but the trajectory’s success confirms the stated tools are sufficient.  
- `calibrate_east_sheet` or `calibrate_west_sheet` are not required here, as `east_metric` and `west_metric` are already in the inventory.  

**Unresolved Case:**  
The role of `split_axes` in the starting stock remains unexplored, as its absence from the final inventory suggests it may not be critical for this specific work order.
