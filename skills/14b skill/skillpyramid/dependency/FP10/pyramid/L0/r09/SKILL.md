---
name: dependency-fp10-r09
description: |
  Provisional Skill: Wall Processing Required for Complete Model
---

### Provisional Skill: Wall Processing Required for Complete Model

**Observations from Trajectory R09:**  
- The trajectory successfully generated `floor_slabs` (via `build_floor_slabs`) and intermediate wall data (`wall_network`, `door_positions`), but publication failed.  
- The `complete_model` target requires "room floors and walls with all scheduled door openings."  
- The inventory at submission lacked `walls_with_openings`, which is produced by `cut_openings` (dependent on `extrude_walls` → `wall_solids`).  

**Supported Rule:**  
To fulfill the `complete_model` deliverable, **walls with openings** (`walls_with_openings`) must be generated via the sequence:  
`extrude_walls` (→ `wall_solids`) → `resolve_door_positions` (→ `door_positions`) → `cut_openings` (→ `walls_with_openings`).  

**Applicability:**  
- This rule applies when the starting_stock includes `assembled_plan` (as in R09) but lacks `walls_with_openings`.  
- The failure to publish in R09 confirms that omitting `extrude_walls`/`cut_openings` invalidates the deliverable.  

**Unresolved Cases:**  
- No evidence rules out alternative paths (e.g., `build_wall_footprints` → `cut_openings`).  
- The necessity of `trace_rooms` or `room_boundaries` for wall processing remains untested.  

**Caveat:**  
A single trajectory cannot confirm this as an *always* rule. Other instances might bypass `extrude_walls` via different toolchains (e.g., direct generation of `wall_solids`).
