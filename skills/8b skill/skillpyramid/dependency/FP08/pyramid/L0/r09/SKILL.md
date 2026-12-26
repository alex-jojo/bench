---
name: dependency-fp08-r09
description: |
  Provisional Skill: **Wall Openings Require Extrusion and Cutting**
---

### Provisional Skill: **Wall Openings Require Extrusion and Cutting**

**Supported Rules:**  
1. **Extrude walls** (`extrude_walls`) must precede **cutting openings** (`cut_openings`) to produce `walls_with_openings`, a required component for the `complete_model`.  
2. **Resolve door positions** (`resolve_door_positions`) alone is insufficient; it must be paired with `cut_openings` to finalize openings.  

**Applicability:**  
This rule applies when the target deliverable includes "scheduled door openings" (e.g., `walls_with_openings`). The trajectory (R09) failed to include `extrude_walls` and `cut_openings`, leading to publication rejection.  

**Unresolved Cases:**  
- **Alternative pathway:** Could `cut_openings` be applied directly to `wall_footprints` (from `build_wall_footprints`) without extrusion? The evidence does not rule this out, as `wall_solids` (required for openings) were not generated in this trajectory.  
- **Tool dependency:** If `wall_solids` is a prerequisite for `cut_openings`, then `extrude_walls` is mandatory. However, the absence of `wall_solids` in the trajectory’s outputs (e.g., `available_outputs` never included it) confirms this step was omitted.  

**Observations:**  
- Trajectory R09’s `publish` step failed due to missing `walls_with_openings`, which requires both `extrude_walls` and `cut_openings`.  
- The sequence `resolve_door_positions` → `cut_openings` was incomplete without first creating `wall_solids` via `extrude_walls`.  

**Caveats:**  
A single trajectory cannot confirm an "always" rule. Other workflows might bypass `extrude_walls` if `wall_solids` is pre-existing, but this case explicitly lacks it.
