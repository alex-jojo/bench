---
name: dependency-fp04-r20
description: |
  Provisional Skill: Wall Model Construction with Openings
---

### Provisional Skill: Wall Model Construction with Openings

**Supported Rule:**  
To deliver `walls_with_openings`, **extrude_walls** must first generate `wall_solids` from `wall_footprints`, then **resolve_door_positions** must locate openings in model coordinates, followed by **cut_openings** to produce the final output. Submission via **publish** is valid only when `walls_with_openings` is confirmed in the inventory.

**Applicability:**  
- **Starting Stock Requirements:** `wall_footprints` must be pre-existing (as in trajectory R20).  
- **Order Dependency:** `extrude_walls` → `resolve_door_positions` → `cut_openings` is enforced by the need for `wall_solids` (from extrusion) and `door_positions` (for cutting logic).  

**Unresolved Cases:**  
- **Untested Possibility:** Could `resolve_door_positions` be deferred until after `cut_openings` if door data is derived post-extrusion?  
- **Evidence-Ruled Out:** Reusing pre-existing `wall_solids` (without `extrude_walls`) is invalid, as trajectory R20 explicitly required extrusion to generate them.  

**Trajectory Evidence:**  
- R20: `extrude_walls` (step 1) → `resolve_door_positions` (step 2) → `cut_openings` (step 3) → `publish` (step 4) succeeded.  
- `walls_with_openings` was only available after `cut_openings` completed.  

**Alternative Explanations Preserved:**  
- If `wall_solids` were pre-existing (e.g., from a different tool), `extrude_walls` might be skipped. However, this case assumes `wall_footprints` alone are insufficient for `walls_with_openings`.
