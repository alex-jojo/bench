---
name: dependency-fp06-r09
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory establishes that **cut_openings** is a required step to generate **walls_with_openings**, which is necessary for completing the model with scheduled door openings. The evidence rules out the possibility of achieving the target deliverable without this step, as the final `publish` action was rejected, likely due to missing `walls_with_openings`.  

**Observed Conditions:**  
- **Confirmed Outputs:** `assembled_plan`, `door_positions`, `floor_slabs`, `metric_mosaic`, `room_boundaries`, `split_axes`, `wall_axes`, `wall_footprints`, `wall_network`.  
- **Missing Output:** `walls_with_openings` (required for integrating door openings into walls).  
- **Untested Possibility:** Could `door_positions` alone suffice to validate door openings without modifying walls?  
- **Ruled Out:** The absence of `cut_openings` (and thus `walls_with_openings`) directly contradicts the target of "deliver the room floors and walls with all scheduled door openings."  

**Alternative Explanations:**  
- The rejection could also stem from incomplete validation of `room_boundaries` or `wall_network`, but the trajectory explicitly includes `room_boundaries` and `wall_network` in available outputs.  
- The `metric_mosaic` and `assembled_plan` may already incorporate door positions, but the missing `walls_with_openings` suggests a disconnect between door placements and wall structures.  

**Applicability:**  
This skill applies to workflows where door openings must be physically integrated into wall solids (`walls_with_openings`) for model completeness, as seen in the rejection of the final submission.
