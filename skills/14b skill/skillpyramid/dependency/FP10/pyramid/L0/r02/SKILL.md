---
name: dependency-fp10-r02
description: |
  Provisional Skill: **Cut Openings in Wall Solids After Extrusion**
---

### Provisional Skill: **Cut Openings in Wall Solids After Extrusion**

**Supported Rules and Observations**  
- **Required Output**: `walls_with_openings` depends on `cut_openings`, which requires `wall_solids` (produced by `extrude_walls`) and `door_positions` (produced by `resolve_door_positions`).  
- **Trajectory R02** executed `extrude_walls` (step 7) and `resolve_door_positions` (step 3), but **did not invoke `cut_openings`** before attempting submission. This omission explains the `publication_rejected` outcome, as `walls_with_openings` was not in the inventory.  
- **Confirmed Inventory** after step 7 included `wall_solids` and `door_positions`, making `cut_openings` the next logical step.  

**Untested Possibility vs. Evidence-Ruled-Out Cases**  
- **Evidence Rules Out**: Submitting without `cut_openings` (as observed in R02) fails to meet the required output.  
- **Untested Possibility**: Alternative sequences (e.g., reordering `resolve_door_positions` after `extrude_walls`) are not validated here but remain permissible under the task’s flexibility to reorder independent operations.  

**Applicability**  
This rule applies when `wall_solids` and `door_positions` are confirmed, and `cut_openings` is the missing step to achieve `walls_with_openings`. Prior steps like `split_intersections`, `weld_endpoints`, and `trace_rooms` are contextually relevant but not strictly required for this specific deliverable.  

**Cited Trajectory**  
- R02: Steps 1–7 completed `extrude_walls` and `resolve_door_positions`, but `cut_openings` was unexecuted, leading to failed submission.
