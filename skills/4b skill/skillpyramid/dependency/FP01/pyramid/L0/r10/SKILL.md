---
name: dependency-fp01-r10
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory establishes that the successful completion of the floor-plan model (deliverable `complete_model`) relies on the sequence: `extrude_walls → resolve_door_positions → cut_openings → trace_rooms → build_floor_slabs`, followed by `publish`. These steps generate required outputs (`wall_solids`, `door_positions`, `walls_with_openings`, `room_boundaries`, `floor_slabs`) and align with the starting stock (`assembled_plan`, `split_axes`, `wall_axes`, etc.).  

**Observed Rules:**  
1. **Required Outputs:** `publish` is only valid when all artifacts (`floor_slabs`, `walls_with_openings`, `room_boundaries`, `assembled_plan`) are in the confirmed inventory.  
2. **Single-Use Processing:** Repeating operations (e.g., `extrude_walls` after `wall_solids` is already present) voids the candidate, but the trajectory avoids this.  
3. **Order Flexibility:** Independent operations (e.g., `trace_rooms` and `split_intersections`) can be reordered, as seen in the trajectory’s use of `split_axes` before `trace_rooms`.  

**Untested Possibility:**  
The absence of `calibrate_mosaic` (produces `metric_mosaic`) in the trajectory suggests that mosaic calibration may not be required for this instance, though the starting stock includes `assembled_plan` and calibrated fragments (`east_metric`, `west_metric`). This could imply that the assembled plan already satisfies metric consistency, but this remains unverified.  

**Alternative Explanation:**  
The success of `publish` might depend on the presence of `wall_network` (from `weld_endpoints`), which is in the starting stock. However, the trajectory does not explicitly use `weld_endpoints`, leaving open the possibility that the existing `wall_network` suffices without additional processing. This aligns with the rule that "independent legal operations may be reordered," but the trajectory’s steps are sufficient to meet the target.
