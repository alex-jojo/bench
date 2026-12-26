---
name: dependency-fp01-r07
description: |
  Skill: Door Position Resolution Dependency
---

### Skill: Door Position Resolution Dependency  
**Supported Rule**: To produce `door_positions`, the tool `resolve_door_positions` must be applied **after** `cut_openings` generates `walls_with_openings`.  
**Applicability**: This rule applies when the target deliverable is `door_positions` and the inventory lacks `walls_with_openings` or `door_positions`.  
**Unresolved Case**: The trajectory in **R07** skipped `cut_openings` and `resolve_door_positions`, leading to a failed publication. This does not confirm a universal "always" rule but highlights a necessary sequence in this instance.  
**Alternative Explanation**: If `walls_with_openings` were already present (e.g., from prior steps not recorded), `resolve_door_positions` could be applied directly. However, the observed inventory in **R07** lacked `walls_with_openings`, ruling out this possibility.  
**Citation**: Trajectory **R07** (steps 1–5) shows `door_positions` was never generated, while `walls_with_openings` was absent from available outputs.
