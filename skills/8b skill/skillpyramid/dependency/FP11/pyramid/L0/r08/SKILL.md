---
name: dependency-fp11-r08
description: |
  Skill:
---

### Skill:  
**Provisional Rule:** If the required output is `walls_with_openings`, then extrude walls to produce `wall_solids` before cutting openings, rather than building wall footprints.  

### Observations:  
- The trajectory failed at `build_wall_footprints` (step 7), which was attempted after creating `wall_network` but before extruding walls. This suggests that `build_wall_footprints` is not a prerequisite for `walls_with_openings`.  
- The required output `walls_with_openings` depends on `cut_openings`, which requires `wall_solids` (produced by `extrude_walls`). However, `extrude_walls` was never executed in this trajectory.  
- The failure to execute `extrude_walls` and the attempt to use `build_wall_footprints` (which was voided) indicate that the correct sequence involves extruding walls first, not building footprints.  

### Untested Possibility vs. Rules Out:  
- **Untested possibility:** `build_wall_footprints` might be optional in some workflows, but this case rules it out for the target output `walls_with_openings`.  
- **Evidence rules out:** The attempt to use `build_wall_footprints` led to a voided candidate, confirming it is not part of the required sequence for this task.  

### Alternative Explanations:  
- The failure could stem from missing dependencies (e.g., `extrude_walls` was not executed), but the trajectory does not include this step.  
- The workflow might require additional steps (e.g., `resolve_door_positions`) to produce `door_positions` before `cut_openings`, but this is not observed in the provided data.  

### Applicability:  
This rule applies when the target output is `walls_with_openings` and the inventory includes `wall_network` or `wall_axes` but lacks `wall_solids`. It does not apply to workflows requiring `wall_footprints` as an intermediate step.
