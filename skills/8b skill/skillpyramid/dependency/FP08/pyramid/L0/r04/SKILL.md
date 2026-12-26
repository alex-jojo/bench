---
name: dependency-fp08-r04
description: |
  Skill: Sequential Processing for Wall Openings
---

### Skill: Sequential Processing for Wall Openings  
**Supported Rule**: After resolving door positions (`resolve_door_positions`), the next required step is to cut openings using `cut_openings` with `door_positions` as input. This must occur before publication.  
**Applicability**: Valid when `door_positions` is available and the target output `walls_with_openings` is required.  
**Unresolved Case**: If `door_positions` is absent, `cut_openings` cannot proceed, but this scenario is not tested here.  
**Evidence**: Trajectory R04 failed publication because `walls_with_openings` was never generated. The steps `resolve_door_positions` (step 3) was completed, but `cut_openings` was omitted, leaving the required output missing.  
**Alternative Explanation**: The absence of `walls_with_openings` could also stem from missing prerequisites like `wall_solids`, but the starting stock includes `wall_network` and `split_axes`, which are upstream of wall solids. However, the trajectory did not attempt `extrude_walls` or `cut_openings`, making the missing step explicit.  

**Citation**: Trajectory R04 (step 4 publication rejection) confirms that `walls_with_openings` is mandatory for acceptance.
