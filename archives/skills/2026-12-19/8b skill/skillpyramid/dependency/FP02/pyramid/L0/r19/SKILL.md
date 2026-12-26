---
name: dependency-fp02-r19
description: |
  Skill: **Cut Openings After Resolving Door Positions**
---

### Skill: **Cut Openings After Resolving Door Positions**
- **Supported Rule**: To achieve the deliverable `walls_with_openings`, the sequence `extrude_walls` → `resolve_door_positions` → `cut_openings` is required.  
- **Applicability**: This rule applies when the target output is `walls_with_openings`, and the inventory includes `wall_solids`, `door_positions`, and the tool `cut_openings`.  
- **Unresolved Case**: The trajectory **R19** failed to call `cut_openings`, leading to a publication rejection. This rules out the possibility that `resolve_door_positions` alone suffices for openings. However, alternative paths (e.g., using pre-existing openings) are not tested here.  
- **Observation**: Step 4 in **R19** failed because `walls_with_openings` was absent, confirming that `cut_openings` is mandatory.  

**Citation**: Trajectory R19 (steps 1–4) demonstrates that omitting `cut_openings` invalidates the deliverable.
