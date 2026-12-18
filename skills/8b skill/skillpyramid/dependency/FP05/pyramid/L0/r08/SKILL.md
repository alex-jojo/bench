---
name: dependency-fp05-r08
description: |
  Skill: Completing the Floor-Plan Model
---

### Skill: Completing the Floor-Plan Model  
**Supported Rules**:  
- To achieve `complete_model`, **extrude_walls** (to generate `wall_solids`) and **cut_openings** (to produce `walls_with_openings`) are required. These steps ensure walls are fully constructed and door openings are incorporated.  
- **Publish** can only succeed if all required outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`, and `assembled_plan`) are present.  

**Applicability**:  
- This trajectory (R08) failed because `wall_solids` and `walls_with_openings` were missing. The steps `extrude_walls` and `cut_openings` were omitted, leaving incomplete walls without openings.  
- The existing outputs (e.g., `wall_footprints`, `door_positions`, `floor_slabs`) are insufficient for the final deliverable.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `wall_footprints` alone suffice for wall construction? The evidence rules this out, as `wall_solids` (extruded walls) are explicitly needed for the 3D structure.  
- **Alternative Explanation**: If `cut_openings` was skipped, perhaps `door_positions` could be integrated differently. However, the rejection confirms that `walls_with_openings` is a mandatory artifact.  

**Citation**: Trajectory R08’s failure (step 7) validates the necessity of `walls_with_openings` for publication. The missing `extrude_walls` and `cut_openings` steps are critical for completing the model.
