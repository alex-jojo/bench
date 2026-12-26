---
name: dependency-fp01-r07
description: |
  Skill: Resolving Door Positions Requires Wall Openings Data
---

### Skill: Resolving Door Positions Requires Wall Openings Data  
**Supported Rule**: To produce `door_positions`, the tool `resolve_door_positions` must be applied after obtaining `walls_with_openings` (or equivalent wall data with openings).  
**Applicability**: This rule applies when the target output is `door_positions` and the inventory lacks `walls_with_openings`.  
**Unresolved Case**: The trajectory omitted `cut_openings` or `extrude_walls`, which are prerequisites for `walls_with_openings`. Without these, `resolve_door_positions` cannot execute.  
**Evidence**:  
- Trajectory `R07` failed to generate `door_positions` because `resolve_door_positions` was never called (Step 5 used `publish` directly).  
- `walls_with_openings` was not in the final inventory, indicating missing prior steps.  
**Alternative Explanation**: If `walls_with_openings` were already present via an unlogged step or starting stock, `resolve_door_positions` might have succeeded. However, the recorded inventory does not include it.  
**Citation**: Trajectory `R07` (steps 1–5), where `door_positions` was absent at submission.
