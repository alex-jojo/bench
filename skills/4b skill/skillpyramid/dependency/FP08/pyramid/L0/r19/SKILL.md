---
name: dependency-fp08-r19
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
**"Generate walls with scheduled openings by extruding walls, resolving door positions, and cutting openings."**  

**Supported Rules:**  
- **Extrude walls** (`extrude_walls`) produces `wall_solids`, which is a prerequisite for `cut_openings` to create `walls_with_openings`.  
- **Resolve door positions** (`resolve_door_positions`) identifies openings in model coordinates, enabling `cut_openings` to act on them.  
- **Cut openings** (`cut_openings`) directly generates the required output `walls_with_openings` when `wall_solids` and `door_positions` are available.  
- **Publish** (`publish`) is triggered only when all artifacts (including `walls_with_openings`) are confirmed in the inventory.  

**Tested Possibility:**  
The sequence of `extrude_walls → resolve_door_positions → cut_openings` successfully produces `walls_with_openings` (step 3) and completes the work order (step 4). This path is validated by the terminal `publication_accepted` outcome.  

**Untested Possibility:**  
Alternative calibration steps (e.g., `calibrate_east_sheet`, `calibrate_west_sheet`, or `calibrate_mosaic`) could have been used to prepare the drawing, but the trajectory relies on pre-existing outputs like `assembled_plan` and `metric_mosaic` from the starting stock. These tools are not required here, as the task is completed without needing recalibration.  

**Unresolved Cases:**  
- The role of `split_axes` or `wall_axes` in defining openings is not explicitly addressed in the trajectory.  
- Whether `weld_endpoints` or `trace_rooms` could alter the wall structure without affecting the final output remains unexplored.  

**Observations Cited:**  
- Trajectory ID: `R19`  
- Key outputs: `wall_solids` (step 1), `door_positions` (step 2), `walls_with_openings` (step 3).  
- Final submission confirms `walls_with_openings` is in the confirmed inventory.
