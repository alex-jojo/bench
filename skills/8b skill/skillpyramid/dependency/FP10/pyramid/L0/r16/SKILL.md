---
name: dependency-fp10-r16
description: |
  Provisional Skill: **Cut Openings After Door Position Resolution**
---

### Provisional Skill: **Cut Openings After Door Position Resolution**  
**Applicability**: When door positions are resolved (`door_positions` is available), the next required step is to cut openings in wall solids to produce `walls_with_openings`. This is inferred from the trajectory’s failure to include `cut_openings` despite having `door_positions` and `wall_solids` (implied via `wall_network` and `wall_footprints`).  

**Observations**:  
- The trajectory successfully resolved door positions (Step 4) but skipped `cut_openings`, resulting in the absence of `walls_with_openings` at publication (Step 8).  
- The required output `walls_with_openings` was never generated, leading to publication rejection.  

**Untested Possibility**:  
- The missing `cut_openings` step might be necessary to produce the target output. However, this is not confirmed by the trajectory, as the process was terminated before attempting it.  

**Alternative Explanations**:  
- The workflow might require additional steps (e.g., `extrude_walls` to generate `wall_solids` before `cut_openings`), but this is not explicitly tested here.  
- The rejection could stem from missing dependencies (e.g., `wall_solids` not being fully prepared), though `wall_network` and `wall_footprints` suggest partial wall construction.  

**Rule**: If `door_positions` and `wall_solids` are available, `cut_openings` must be executed to satisfy the `walls_with_openings` requirement. This is supported by the trajectory’s failure to include this step, but cannot be generalized as an absolute rule without further validation.  

**Citation**: Trajectory R16 (FP10) demonstrates the necessity of `cut_openings` when door positions are resolved, but the absence of this step invalidates the final delivery.
