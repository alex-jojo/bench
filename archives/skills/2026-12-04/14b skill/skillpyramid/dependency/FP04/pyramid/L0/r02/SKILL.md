---
name: dependency-fp04-r02
description: |
  Provisional Skill: **Cut Openings After Door Positioning for Wall Completion**
---

### Provisional Skill: **Cut Openings After Door Positioning for Wall Completion**

**Supported Rules**  
- To deliver `walls_with_openings`, the `cut_openings` tool **must be executed after** `resolve_door_positions` (which produces `door_positions`).  
- The trajectory shows that `resolve_door_positions` was completed (observed in `available_outputs` at step 7), but `cut_openings` was never invoked, leaving `walls_with_openings` absent. This directly caused the `publish` failure (observed in step 8).  

**Applicability**  
- This rule applies when the target deliverable requires `walls_with_openings`, as in this work order. The `cut_openings` step depends on prior completion of wall solids (`wall_solids`, produced by `extrude_walls`) and door positioning (`door_positions`).  

**Unresolved Cases**  
- The evidence does not confirm whether `cut_openings` would succeed if executed here, as this trajectory was not tested with it. Alternative explanations (e.g., missing dependencies like `wall_solids`) are ruled out by the inventory observed at step 7, which includes `wall_solids`.  

**Cited Trajectory**  
- **ID**: R02  
- **Observation**: `publish` failed due to missing `walls_with_openings` despite all prior steps.  
- **Key Missing Action**: `cut_openings` was not executed, even though its input (`door_positions`) was available.
