---
name: dependency-fp02-r04
description: |
  Skill: Completing the Floor-Plan Model
---

### Skill: Completing the Floor-Plan Model  
**Supported Rules:**  
1. **Extrude Walls Before Openings:** To create walls_with_openings, the wall_solids (produced by `extrude_walls`) must exist. This step is missing in the trajectory.  
2. **Cut Openings After Extrusion:** The `cut_openings` tool requires wall_solids as input, which were not generated in the recorded steps.  
3. **Dependency on Wall Network:** The `weld_endpoints` output (`wall_network`) is used but does not replace the need for `extrude_walls` to form solid walls.  

**Applicability:**  
- The trajectory fails to produce `wall_solids` or `walls_with_openings`, which are critical for the `complete_model` deliverable.  
- The `resolve_door_positions` step generates `door_positions`, but without `walls_with_openings`, the openings cannot be applied to the walls.  

**Unresolved Cases:**  
- **Untested Possibility:** The `extrude_walls` and `cut_openings` steps might be required to satisfy the `complete_model` requirement.  
- **Evidence Rules Out:** The existing steps (e.g., `weld_endpoints`, `trace_rooms`, `build_floor_slabs`) are insufficient alone, as the publication was rejected.  

**Trajectory Reference:**  
- **R04 (FP02):** The missing `extrude_walls` and `cut_openings` steps are inferred as critical for the deliverable, despite the trajectory’s failure.  

**Preserved Alternatives:**  
- The `assembled_plan` and `metric_mosaic` might not require additional steps, but their integration with walls and openings remains unverified.  
- The `source_sheets` and `split_axes` are already present, but their role in the final model is not explicitly tied to the rejection.
