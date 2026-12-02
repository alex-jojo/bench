---
name: dependency-fp02-r17
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The sequence of operations `build_wall_footprints`, `extrude_walls`, `cut_openings`, `trace_rooms`, `build_floor_slabs`, and `publish` is sufficient to complete the floor-plan model when the starting stock includes `assembled_plan`, `door_positions`, and `metric_mosaic`.  

**Observed Conditions:**  
- All steps in the trajectory were executed without failure, confirming the validity of the sequence.  
- The final `publish` action succeeded, indicating all required artifacts (`floor_slabs`, `wall_solids`, `walls_with_openings`, `room_boundaries`) were present in the inventory.  
- The starting stock included `assembled_plan` and `metric_mosaic`, which may bypass the need for `stitch_sheets` or `calibrate_mosaic`.  

**Tested vs. Untested Possibilities:**  
- **Ruled Out:** Calibration of individual sheets (`calibrate_east_sheet`, `calibrate_west_sheet`) or the mosaic (`calibrate_mosaic`) is unnecessary because `assembled_plan` and `metric_mosaic` are already in the starting stock.  
- **Untested:** Whether `split_intersections` or `resolve_door_positions` are required. The trajectory omitted these tools, but `door_positions` is already present in the starting stock, suggesting they may not be needed.  

**Alternative Explanations:**  
- The presence of `assembled_plan` in the starting stock might imply that `stitch_sheets` was already completed, but this is not explicitly confirmed in the trajectory.  
- The use of `trace_rooms` and `build_floor_slabs` could be alternative paths to achieving `room_boundaries` and `floor_slabs`, but the trajectory’s steps are sufficient to meet the target.  

**Applicability:**  
This skill applies to instances where starting stock includes pre-processed artifacts (e.g., `assembled_plan`, `door_positions`) and the required deliverable can be completed via a standardized sequence of wall and floor operations.
