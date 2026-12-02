---
name: dependency-fp10-r13
description: |
  Skill: Door Position Generation Dependency
---

### Skill: Door Position Generation Dependency  
**Supported Rule**: To produce `door_positions`, the sequence `cut_openings` → `resolve_door_positions` is required.  
**Applicability**: This rule applies when the target output is `door_positions` and the inventory lacks `walls_with_openings` or `door_positions`.  
**Unresolved Cases**: If `walls_with_openings` is already present (e.g., via alternative workflows), `cut_openings` may be skipped, but this trajectory rules out such a scenario.  
**Evidence**:  
- Trajectory R13 failed to generate `door_positions` despite having `wall_solids` (step 5).  
- `cut_openings` and `resolve_door_positions` were omitted, confirming their necessity in this context.  
- The rejection of `publish` (step 6) directly links to the absence of `door_positions`.  
**Alternative Explanations**:  
- If `walls_with_openings` were pre-existing (not tested here), `resolve_door_positions` might suffice alone.  
- The absence of `door_positions` could also stem from missing `wall_solids` or calibration steps (e.g., `calibrate_east_sheet`), but this trajectory’s inventory includes `metric_mosaic` and `assembled_plan`, suggesting those are not the root cause.  

This skill highlights a conditional dependency but does not establish an absolute rule due to the single-case limitation.
