---
name: dependency-fp01-r18
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory confirms that `cut_openings` is the correct tool to produce `walls_with_openings` when preceded by `resolve_door_positions` (to locate openings) and `extrude_walls` (to generate wall solids). The sequence of operations in the trajectory (split_intersections → weld_endpoints → build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings) directly aligns with the required deliverable, validated by the successful `publish` step.  

**Observed Conditions:**  
- `cut_openings` produces the required output `walls_with_openings` after all prerequisite steps are completed.  
- The inventory includes `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`), which are necessary inputs for `cut_openings`.  
- The final `publish` confirms that `walls_with_openings` is in the confirmed inventory, satisfying the work order.  

**Tested vs. Untested Possibilities:**  
- **Tested:** `cut_openings` is the only tool in the trajectory that produces `walls_with_openings`, and its success is confirmed by the terminal `publish`. No alternative tool (e.g., `split_intersections` or `weld_endpoints`) is used for this output.  
- **Untested:** The possibility of using `stitch_sheets` or `calibrate_mosaic` to indirectly prepare walls for openings is not explored in this trajectory. These tools are not required for the final output, but their absence does not invalidate the current solution.  

**Alternative Explanations:**  
- The success of `cut_openings` could depend on the availability of `wall_solids` and `door_positions`, both of which are explicitly present in the inventory at the step where `cut_openings` is called.  
- The trajectory’s order of operations (e.g., `split_intersections` before `weld_endpoints`) may be a legal reordering of independent steps, as permitted by the rules.  

**Applicability:**  
This skill applies to work orders requiring the creation of walls with scheduled openings, provided the prerequisite steps (wall solids, door positions) are completed and the correct tool is used.
