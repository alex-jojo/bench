---
name: dependency-fp04-r20
description: |
  Provisional Skill: **Cutting Scheduled Openings in Walls**
---

### Provisional Skill: **Cutting Scheduled Openings in Walls**

**Supported Rule**:  
To produce `walls_with_openings`, the sequence `extrude_walls → resolve_door_positions → cut_openings` is required. This is established by trajectory **R20**, where:  
- `extrude_walls` generated `wall_solids` (necessary input for `cut_openings`).  
- `resolve_door_positions` produced `door_positions` (required for scheduling openings).  
- `cut_openings` combined these to yield `walls_with_openings`, enabling submission.  

**Applicability**:  
This sequence applies when `wall_solids` and `door_positions` are not pre-existing in `starting_stock`. The rule is specific to the need for full-height walls (`wall_solids`) and resolved door coordinates before cutting.  

**Unresolved Cases**:  
- Whether `resolve_door_positions` can be skipped if `door_positions` are inferred from `assembled_plan` or `split_axes` (not tested here).  
- If alternative inputs (e.g., pre-calibrated metrics) could bypass `extrude_walls` (e.g., if `wall_solids` were already in `starting_stock`).  

**Evidence**:  
- Trajectory **R20** confirms the sequence succeeds.  
- Repeating `extrude_walls` or `cut_openings` without proper inputs would void the candidate (per public rules).  

**Alternative Explanations**:  
- `resolve_door_positions` might depend on `metric_mosaic` or `split_axes` (not explicitly tested here).  
- `wall_solids` could theoretically be derived from `wall_network` or `wall_footprints` in other scenarios.
