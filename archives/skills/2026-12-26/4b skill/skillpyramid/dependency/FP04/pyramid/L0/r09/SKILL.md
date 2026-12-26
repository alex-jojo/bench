---
name: dependency-fp04-r09
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The complete model requires both **wall_solids** (generated via `extrude_walls`) and **walls_with_openings** (generated via `cut_openings`). The trajectory omitted `extrude_walls`, leaving wall_solids missing, which is necessary for `cut_openings` to produce walls_with_openings. This omission caused the final `publish` to fail, as the required artifact `walls_with_openings` was not present in the inventory.

**Established Conditions:**  
- **`extrude_walls`** must be performed before `cut_openings` to generate wall_solids.  
- **`walls_with_openings`** is a prerequisite for the complete_model deliverable.  
- The trajectory included `resolve_door_positions` but not `cut_openings`, leaving door openings unlinked to walls.  

**Un tested Possibility:**  
Could `walls_with_openings` be generated without `extrude_walls` (e.g., via alternative tooling)? The evidence rules this out, as `extrude_walls` is the only tool producing `wall_solids`, and `cut_openings` depends on wall_solids.  

**Alternative Explanation:**  
The failure might also stem from incomplete tracing of rooms (`trace_rooms`) or misalignment of axes, but the trajectory’s `split_intersections` and `weld_endpoints` suggest axes were properly processed. The critical gap remains the absence of `extrude_walls`.
