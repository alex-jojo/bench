---
name: dependency-fp04-r13
description: |
  Provisional Skill: Resolve Door Positions for Model Coordinates
---

### Provisional Skill: Resolve Door Positions for Model Coordinates

**Supported Rule**:  
To deliver the required `door_positions` output, the `resolve_door_positions` tool **must be executed**. This is the only operation that produces `door_positions` (as per tool definitions). The trajectory shows that the agent attempted to publish without this step, leading to a rejected submission (observation: `publication_rejected`). 

**Applicability**:  
- **Required Input**: The tool likely depends on prior wall geometry (e.g., `wall_solids` or `wall_network`, which were produced in steps 3 and 1, respectively).  
- **Execution Order**: `resolve_door_positions` should be called **after** wall solids are generated (`extrude_walls`) and **before** submission.  

**Observations from Trajectory R13**:  
- The agent completed `weld_endpoints`, `build_wall_footprints`, `extrude_walls`, and `trace_rooms` but **skipped** `resolve_door_positions`.  
- The inventory after step 4 included `wall_solids` and `room_boundaries`, but **not** `door_positions`, confirming the missing dependency.  
- The failed publication (`process_score = 0.5`) validates that `door_positions` was absent from the inventory.  

**Untested Possibility**:  
Whether `resolve_door_positions` could reuse earlier outputs like `split_axes` or `wall_axes` (available in starting_stock) instead of `wall_solids`. However, the evidence **rules out** omitting this step entirely, as no other tool produces `door_positions`.  

**Alternative Explanations**:  
- The agent might have assumed `door_positions` were in starting_stock, but the initial inventory explicitly lists only `assembled_plan`, `metric_mosaic`, etc., not `door_positions`.  
- A misordering of steps (e.g., `resolve_door_positions` before `extrude_walls`) is invalid, as `extrude_walls` produces `wall_solids`, a likely prerequisite for positioning doors.  

**Conclusion**:  
The trajectory establishes that `resolve_door_positions` is a mandatory, unskippable step for this task. Future agents must execute it to satisfy the required output and enable successful publication.
