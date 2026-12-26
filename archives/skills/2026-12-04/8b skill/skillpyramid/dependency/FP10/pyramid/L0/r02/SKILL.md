---
name: dependency-fp10-r02
description: |
  Skill: **Cut Openings After Door Position Resolution and Wall Extrusion**
---

### Skill: **Cut Openings After Door Position Resolution and Wall Extrusion**

**Supported Rules:**  
1. **Dependency Chain:** To produce `walls_with_openings`, the steps `resolve_door_positions` (to generate `door_positions`) and `extrude_walls` (to generate `wall_solids`) must precede `cut_openings`.  
   - **Applicability:** This sequence is required when the target deliverable is `walls_with_openings`, as evidenced by the trajectory's failure to include `cut_openings` despite having `door_positions` and `wall_solids` in the inventory.  
   - **Observation:** In trajectory `R02`, `cut_openings` was omitted, leading to a rejected publication. The inventory at step 7 included `wall_solids` and `door_positions`, which are prerequisites for `cut_openings`.  

2. **Single-Missing-Step Failure:** The absence of `cut_openings` directly invalidated the deliverable, confirming its necessity.  
   - **Applicability:** This rule applies when `walls_with_openings` is the target, and `cut_openings` is not executed after resolving door positions and extruding walls.  
   - **Observation:** The trajectory’s final step (`publish`) failed because `walls_with_openings` was missing, despite all other required outputs (e.g., `wall_solids`, `door_positions`) being present.  

**Unresolved Cases:**  
- **Alternative Path:** Could `cut_openings` be bypassed if door positions were derived differently? The evidence does not rule this out, as the trajectory’s failure could stem from missing steps rather than incorrect order.  
- **Tool Reusability:** The `cut_openings` tool is single-use, so its omission in this instance does not preclude its necessity in other workflows.  

**Citations:**  
- Trajectory `R02` (steps 1–8) demonstrates the absence of `cut_openings` and the presence of prerequisites (`door_positions`, `wall_solids`).  
- The rejected publication confirms that `walls_with_openings` was not in the inventory, validating the necessity of `cut_openings` for the target deliverable.
