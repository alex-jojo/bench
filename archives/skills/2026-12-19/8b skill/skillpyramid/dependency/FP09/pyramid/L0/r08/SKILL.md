---
name: dependency-fp09-r08
description: |
  Provisional Skill: Completing the Floor-Plan Model
---

### Provisional Skill: Completing the Floor-Plan Model  
**Supported Rules:**  
1. **Extrusion and Opening Cuts are Required:** To achieve the `complete_model` deliverable, the workflow must include both `extrude_walls` (to generate `wall_solids`) and `cut_openings` (to produce `walls_with_openings`). These steps were omitted in the trajectory, leading to the publication rejection.  
2. **Dependency Order:** `resolve_door_positions` must precede `cut_openings` to ensure door openings are correctly located in model coordinates.  

**Observations Establish:**  
- The trajectory successfully generated `door_positions`, `room_boundaries`, `floor_slabs`, and other components but lacked `wall_solids` and `walls_with_openings`.  
- The `publish` step failed because the `complete_model` required artifacts not produced (e.g., `wall_solids` and `walls_with_openings`).  

**Untested Possibility:**  
- Could alternative steps (e.g., using `build_wall_footprints` or `calibrate_mosaic`) substitute for `extrude_walls` and `cut_openings`? The evidence does not rule this out, but the trajectory’s failure suggests these steps are critical.  

**Unresolved Cases:**  
- The absence of `wall_solids` and `walls_with_openings` in the inventory directly correlates with the publication rejection, but the exact dependency chain for `complete_model` remains partially unverified.  

**Citation:** Trajectory `R08` (FP09) demonstrates that omitting `extrude_walls` and `cut_openings` results in an incomplete model, confirming their necessity.
