---
name: dependency-fp08-r19
description: |
  Provisional Skill: **Cutting Scheduled Openings in Walls**
---

### Provisional Skill: **Cutting Scheduled Openings in Walls**

**Supported Rule**:  
To deliver `walls_with_openings`, the sequence **`extrude_walls` → `resolve_door_positions` → `cut_openings`** is required. This is established by trajectory **R19**, where:  
- `extrude_walls` generated `wall_solids` (needed as input for `cut_openings`).  
- `resolve_door_positions` produced `door_positions` (required to define openings in `cut_openings`).  
- `cut_openings` directly yielded the target `walls_with_openings`.  

**Applicability**:  
This sequence applies when the starting stock includes `wall_footprints` (as in R19) and the deliverable requires openings in walls. The steps are irreversible and depend on prior processing of wall geometry.  

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Ruled out**: Reordering `resolve_door_positions` before `extrude_walls` is invalid, as `door_positions` depend on wall solids (trajectory R19’s success depends on this order).  
- **Untested**: Whether alternative inputs (e.g., precomputed `door_positions`) could bypass `resolve_door_positions` is unknown.  

**Unresolved Cases**:  
This trajectory does not confirm if `extrude_walls` is strictly necessary if `wall_solids` are already present in starting_stock. Alternative paths (e.g., reusing existing `wall_solids`) remain plausible but untested here.  

**Cited Evidence**: Trajectory R19 (steps 1–3).
