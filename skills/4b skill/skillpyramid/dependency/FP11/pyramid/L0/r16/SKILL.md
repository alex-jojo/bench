---
name: dependency-fp11-r16
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
To deliver walls with scheduled openings cut, first build wall footprints, extrude walls, resolve door positions, then cut openings. The final publication requires all artifacts (e.g., `walls_with_openings`) to be in the inventory.  

**Supported Rules:**  
1. **Dependency Chain:** `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` must be executed in sequence to generate `walls_with_openings`.  
2. **Publication Condition:** `publish` is only valid when `walls_with_openings` and all required outputs (e.g., `assembled_plan`, `door_positions`) are confirmed in `available_outputs`.  

**Un-tested Possibility:**  
Could `cut_openings` be skipped if door positions are inferred from `wall_axes` instead of explicit resolution? The trajectory assumes `resolve_door_positions` is necessary, but this untested alternative might avoid redundant steps.  

**Evidence-Ruled-Out Case:**  
Reusing `wall_solids` without `resolve_door_positions` would fail, as openings must be explicitly scheduled (e.g., `walls_with_openings` requires both wall solids and door positions).  

**Unresolved Case:**  
The role of `split_axes` or `stitch_sheets` in defining opening boundaries is unclear. The trajectory relies on `resolve_door_positions`, but alternative axis-based methods could also validate openings.
