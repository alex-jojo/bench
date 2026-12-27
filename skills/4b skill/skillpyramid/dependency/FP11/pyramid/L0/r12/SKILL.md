---
name: dependency-fp11-r12
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory establishes that the required output `door_positions` is achieved by sequentially applying `extract_wall_axes`, `split_intersections`, `weld_endpoints`, `trace_rooms`, and `resolve_door_positions`, followed by `publish`. These steps are validated by the successful completion of each operation (no irreversible failures) and the final acceptance of the deliverable.  

**Observed Rules:**  
1. **Dependency Chain:** `resolve_door_positions` depends on `trace_rooms`, `split_intersections`, and `weld_endpoints` to compute door positions in model coordinates.  
2. **Single-Use Processing:** No repeated or missing inputs were used in the steps, aligning with the rule that processing is single-use.  
3. **Inventory Reuse:** Starting stock (`assembled_plan`, `east_metric`, `west_metric`) and intermediate outputs (`wall_axes`, `split_axes`, `wall_network`) were correctly reused.  

**Untested Possibility:**  
An alternative path could involve calibrating the mosaic (`calibrate_mosaic`) or using `stitch_sheets` before `trace_rooms`, but the trajectory’s success rules out the necessity of these steps for this specific deliverable.  

**Ruled-Out Explanation:**  
Repeating completed processing (e.g., reapplying `weld_endpoints`) or omitting required steps (e.g., skipping `trace_rooms`) would void the candidate, as evidenced by the trajectory’s adherence to the single-use and dependency rules.  

**Unresolved Case:**  
The role of `calibrate_mosaic` in this instance is untested, as the deliverable was completed without it. However, the success of the current steps suggests it is not required for this particular work order.
