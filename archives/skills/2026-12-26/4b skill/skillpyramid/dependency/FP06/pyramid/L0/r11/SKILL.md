---
name: dependency-fp06-r11
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The sequence of operations `split_intersections`, `weld_endpoints`, `build_wall_footprints`, `extrude_walls`, `resolve_door_positions`, and `cut_openings` reliably generates `walls_with_openings` when applied in order, given the starting stock `assembled_plan`, `metric_mosaic`, and `wall_axes`.  

**Established Observations:**  
- The trajectory confirms that `cut_openings` (step 6) produces `walls_with_openings` as required, relying on prior outputs like `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`).  
- The `split_intersections` and `weld_endpoints` steps are critical for preparing the wall network, as their outputs (`split_axes`, `wall_network`) are prerequisites for `extrude_walls` and `resolve_door_positions`.  

**Untested Possibility vs. Ruled-Out Explanation:**  
- **Untested:** Could `walls_with_openings` be achieved without `resolve_door_positions` (e.g., via direct modification of `wall_solids`)? The trajectory does not explore this alternative.  
- **Ruled-Out:** The `cut_openings` tool explicitly requires `door_positions` (step 5), and the trajectory’s success hinges on this dependency. Without `door_positions`, `cut_openings` would fail, as evidenced by the absence of `walls_with_openings` in earlier steps.  

**Alternative Explanations:**  
- The `split_intersections` step might have been redundant if `wall_axes` already implied axis intersections, but the trajectory’s success depends on explicitly splitting axes to generate `split_axes`.  
- The `weld_endpoints` step could have been skipped if `wall_axes` already formed a continuous network, but the trajectory includes it to ensure coherence, as confirmed by the presence of `wall_network` in the inventory.  

**Applicability:**  
This skill applies to work orders requiring precise cutting of scheduled openings in walls, where prior steps must establish a coherent wall network and door positions.
