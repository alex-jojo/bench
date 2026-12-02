---
name: dependency-fp09-r08
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory confirms that `extrude_walls` must be executed before `cut_openings` to generate `wall_solids`, which are required for creating `walls_with_openings` (produced by `cut_openings`). The failure to include `extrude_walls` in the steps led to the rejection of the final `publish` action, as `walls_with_openings` was missing from the inventory.  

**Observations:**  
- **Confirmed Rule:** `extrude_walls` (produces `wall_solids`) is a prerequisite for `cut_openings` (produces `walls_with_openings`).  
- **Untested Possibility:** Could `cut_openings` operate directly on unextruded wall data (e.g., `wall_axes` or `wall_network`) without requiring `wall_solids`? The trajectory does not test this, as `cut_openings` was not applied in the final steps.  
- **Alternative Explanation:** The rejection of `publish` might also stem from incomplete processing of `room_boundaries` or `door_positions`, but the critical missing link remains `wall_solids` for door openings.  

**Applicability:**  
This rule applies to workflows requiring door openings in walls, ensuring `extrude_walls` is performed before `cut_openings` to validate the dependency chain.  

**Trajectory ID:** R08  
**Key Steps:**  
- `stitch_sheets` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `resolve_door_positions` → `trace_rooms` → `build_floor_slabs` (missing `extrude_walls` and `cut_openings`).
