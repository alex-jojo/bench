---
name: dependency-fp02-r19
description: |
  Skill: **Cut Openings After Door Position Resolution**
---

### Skill: **Cut Openings After Door Position Resolution**  
**Supported Rule**: To produce `walls_with_openings`, the tool `cut_openings` must be executed **after** `resolve_door_positions` and `extrude_walls` have completed. This sequence ensures wall solids (`wall_solids`) and door positions (`door_positions`) are available as inputs for cutting openings.  

**Observations**:  
- Trajectory `R19` failed to call `cut_openings`, resulting in the absence of `walls_with_openings` during submission.  
- `resolve_door_positions` and `extrude_walls` were executed, but their outputs alone cannot fulfill the target deliverable.  
- The `publish` step was prematurely invoked, as `walls_with_openings` was not in the inventory.  

**Unresolved Case**:  
- The tool `cut_openings` requires both `wall_solids` and `door_positions` as inputs. While `wall_solids` was generated via `extrude_walls`, the absence of `door_positions` in the starting stock (despite being produced in step 2) suggests a potential dependency gap. However, the trajectory’s step 2 explicitly produced `door_positions`, so this is not a valid rule-out.  

**Alternative Explanations**:  
- If `cut_openings` had been executed after step 2, `walls_with_openings` would have been available for submission.  
- The failure in `R19` does not preclude other trajectories from succeeding with this sequence, as this instance may involve unique constraints (e.g., missing intermediate outputs in starting stock).  

**Applicability**: This rule applies when the target deliverable is `walls_with_openings` and the starting stock includes `wall_solids` and `door_positions`.
