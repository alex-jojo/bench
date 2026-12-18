---
name: dependency-fp08-r17
description: |
  Skill: **Cut Openings After Extruding Walls**
---

### Skill: **Cut Openings After Extruding Walls**
**Supported Rule**: To produce `walls_with_openings`, the `cut_openings` tool must be applied after `extrude_walls` to ensure wall solids are modified with scheduled openings.  
**Applicability**: This rule applies when the target deliverable explicitly requires walls with openings (e.g., `walls_with_openings`), and `extrude_walls` has already generated `wall_solids`.  
**Unresolved Case**: The trajectory (R17) failed to include `cut_openings`, leading to a rejected submission. This confirms that omitting this step invalidates the deliverable, but it does not rule out alternative paths (e.g., using `resolve_door_positions` first).  
**Observations**:  
- Step 5 produced `wall_solids` (extruded walls).  
- Step 7 attempted `publish` without `walls_with_openings`, which was missing from the inventory.  
- The absence of `cut_openings` in the trajectory directly correlates with the publication rejection.  
**Alternative Explanation**: If `resolve_door_positions` had been used before `cut_openings`, it might have influenced opening placement, but this was not tested in the instance.  

**Citation**: Trajectory R17 (steps 1–7) demonstrates that `cut_openings` is a required step for the deliverable, as its absence caused the submission to fail.
