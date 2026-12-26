---
name: dependency-fp08-r18
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The process of completing the floor-plan model requires sequential steps to construct walls and floors, but the final publication fails due to unresolved door openings.  

**Observations:**  
- The trajectory executed `extract_wall_axes`, `split_intersections`, `weld_endpoints`, `build_wall_footprints`, and `extrude_walls`, producing `wall_axes`, `split_axes`, `wall_network`, `wall_footprints`, and `wall_solids`.  
- The final `publish` action was **rejected**, indicating the deliverable lacked critical components.  
- The required output `complete_model` includes **door openings**, but `resolve_door_positions` (a tool producing `door_positions`) was **never invoked** in the trajectory.  

**Tested vs. Ruled-Out Possibilities:**  
- **Untested possibility:** The rejection could stem from missing `door_positions`, which are required for the final model. The trajectory did not include `resolve_door_positions`, leaving this unverified.  
- **Ruled-out possibility:** The rejection is **not** due to missing wall or floor components (e.g., `wall_solids` or `floor_slabs`), as these were successfully generated.  

**Alternative Explanations:**  
- The rejection might result from an invalid combination of outputs (e.g., `assembled_plan` and `metric_mosaic` not aligning with `wall_solids`).  
- The `publish` tool may require additional validation steps (e.g., checking for overlapping walls) not explicitly addressed in the trajectory.  

**Applicability:**  
The skill applies to workflows where sequential wall/floor construction is followed by publication, but **door openings must be resolved** to meet acceptance criteria. The missing `resolve_door_positions` step is critical for valid submission.
