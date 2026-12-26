---
name: dependency-fp08-r17
description: |
  Skill: Wall Openings Require Door Position Resolution
---

### Skill: Wall Openings Require Door Position Resolution  
**Supported Rule**: To produce `walls_with_openings`, the `cut_openings` tool must be executed after obtaining `door_positions`.  
**Applicability**: This rule applies when the target output is `walls_with_openings` and `door_positions` is not already in the inventory.  
**Observations**:  
- Trajectory R17 failed to include `resolve_door_positions` or `cut_openings`, leaving `walls_with_openings` ungenerated.  
- `door_positions` was never produced, making `cut_openings` infeasible.  
**Unresolved Case**: If `door_positions` were pre-existing (e.g., from prior steps not recorded), `cut_openings` could have been applied. However, the evidence shows it was absent.  
**Alternative Explanation**: The failure might stem from omitting `resolve_door_positions`, not from the sequence of other steps.  
**Citation**: Trajectory R17 (step 7 publication rejection) confirms `walls_with_openings` was never generated.
