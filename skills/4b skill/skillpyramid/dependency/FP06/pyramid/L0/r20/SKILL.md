---
name: dependency-fp06-r20
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The sequence of processing steps—`build_wall_footprints`, `extrude_walls`, `cut_openings`, `trace_rooms`, `build_floor_slabs`—is sufficient to generate the `complete_model` deliverable when starting with `assembled_plan`, `door_positions`, and `metric_mosaic`.  

**Observations:**  
- **Confirmed Conditions:** All steps in the trajectory completed without failure, and the final `publish` action succeeded, indicating the `complete_model` (including `floor_slabs`, `wall_solids`, `walls_with_openings`, and `room_boundaries`) met the target.  
- **Tested Possibility:** The order of `trace_rooms` (step 4) and `build_floor_slabs` (step 5) is validated as effective, as their combined outputs (`room_boundaries` and `floor_slabs`) are part of the final deliverable.  
- **Untested Possibility:** Whether alternative tools (e.g., `split_intersections` or `weld_endpoints`) could replace some steps without affecting the final outcome remains unexplored.  
- **Alternative Explanation:** The success of `publish` could depend on the presence of `assembled_plan` and `door_positions` in the starting stock, which are not modified during the trajectory.  

**Applicability:**  
This skill applies to work orders where the deliverable requires integrating wall footprints, room boundaries, and floor slabs into a unified model, starting with pre-existing fragments (`assembled_plan`, `metric_mosaic`). Resolved door positions (`door_positions`) are critical for aligning openings.  

**Unresolved Case:**  
The role of `split_axes` or `wall_axes` in the final model’s accuracy is not explicitly confirmed, as these outputs were not directly used in the trajectory’s steps.
