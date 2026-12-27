---
name: dependency-fp02-r14
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The sequence of operations `build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings` reliably produces `walls_with_openings` when starting with `assembled_plan`, `metric_mosaic`, `room_boundaries`, `split_axes`, and `wall_axes`. This path is validated by the trajectory’s successful completion (task_success: true) and the final publication of `walls_with_openings`.  

**Observed Conditions:**  
- `walls_with_openings` is generated via the specified steps, confirming the dependency chain:  
  - `build_wall_footprints` (step 1) provides foundational wall data.  
  - `extrude_walls` (step 2) creates full-height wall solids.  
  - `resolve_door_positions` (step 3) maps openings to model coordinates.  
  - `cut_openings` (step 4) applies these positions to the walls.  
- The final `publish` (step 5) is triggered only after all required artifacts are confirmed in the inventory.  

**Untested Possibility:**  
Could `cut_openings` be applied before `resolve_door_positions`? The trajectory does not test this alternative order, and the evidence does not rule it out. However, the success of the recorded steps suggests that resolving door positions first is a validated prerequisite for accurate cutting.  

**Ruled-Out Explanation:**  
Repeating completed operations (e.g., `build_wall_footprints` after step 1) or omitting `resolve_door_positions` would void the candidate, as seen in the rules. The trajectory’s success hinges on executing only the missing operations in the correct order.  

**Alternative Explanations:**  
- The `split_axes` or `wall_network` might influence the cutting process, but the trajectory does not test this.  
- `metric_mosaic` or `source_sheets` could affect calibration, but their role is not explicitly confirmed here.  

**Key Rule:**  
The required output `walls_with_openings` is only achievable via the specific sequence of steps that aligns with the starting inventory and the tool’s defined dependencies.
