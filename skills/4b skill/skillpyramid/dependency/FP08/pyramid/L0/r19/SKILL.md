---
name: dependency-fp08-r19
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The sequence of operations `extrude_walls` → `resolve_door_positions` → `cut_openings` is required to generate `walls_with_openings` for the deliverable.  

**Observations Establish:**  
- **`extrude_walls`** produces `wall_solids`, which are prerequisites for `cut_openings` (step 1).  
- **`resolve_door_positions`** identifies openings in model coordinates, enabling `cut_openings` to act on wall solids (step 2).  
- **`cut_openings`** directly generates the required output `walls_with_openings` (step 3).  
- **`publish`** confirms acceptance of `walls_with_openings` as the final deliverable (step 4).  

**Untested Possibility vs. Ruled-Out Explanation:**  
- **Untested:** Could `walls_with_openings` be achieved via an alternative tool (e.g., `split_intersections` or `stitch_sheets`) without `cut_openings`?  
- **Ruled Out:** No tool in the provided list produces `walls_with_openings` except `cut_openings`, which is explicitly required by the work order.  

**Alternative Explanations:**  
- The success of `cut_openings` depends on prior steps (`extrude_walls` and `resolve_door_positions`), but no evidence contradicts their necessity.  
- The final `publish` action is valid only when all artifacts (including `walls_with_openings`) are confirmed in the inventory, which aligns with the trajectory’s outcome.  

**Applicability:**  
This skill is applicable to work orders requiring the modification of wall solids via scheduled openings, given the dependency chain and tool constraints.
