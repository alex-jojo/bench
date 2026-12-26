---
name: dependency-fp05-r20
description: |
  Skill: Wall Openings Workflow
---

### Skill: Wall Openings Workflow  
**Supported Rule**: To produce `walls_with_openings`, the sequence `build_wall_footprints` → `extrude_walls` → `cut_openings` is required. This is validated by trajectory **R20**, where these steps generated the required output without conflicts.  

**Observations**:  
- `build_wall_footprints` (step 1) and `extrude_walls` (step 2) were necessary to create `wall_solids`, as the starting stock lacked this intermediate.  
- `cut_openings` (step 3) successfully used `door_positions` (from starting stock) to produce `walls_with_openings`, confirming the dependency chain.  
- The final `publish` (step 4) accepted the output, confirming validity.  

**Unresolved Case**:  
- **Alternative pathway**: Could `cut_openings` bypass `extrude_walls` if `wall_solids` were pre-existing? The evidence rules this out, as the starting stock did not include `wall_solids`, making `extrude_walls` indispensable.  

**Applicability**: This sequence applies when `assembled_plan`, `door_positions`, and `wall_axes` are available (as in R20). If `wall_solids` already exist, `extrude_walls` may be skipped, but this remains untested.  

**Citation**: Trajectory R20 (steps 1–4) demonstrates the rule’s success.
