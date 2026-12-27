---
name: dependency-fp08-r14
description: |
  **Skill Output:**
---

**Skill Output:**  
The trajectory confirms that the required output `walls_with_openings` is achieved through the sequence:  
1. **`trace_rooms`** (produces `room_boundaries`)  
2. **`resolve_door_positions`** (uses `room_boundaries` to locate openings)  
3. **`cut_openings`** (applies door positions to wall solids).  

**Supported Rules:**  
- **Dependency Chain:** `trace_rooms` → `resolve_door_positions` → `cut_openings` must be executed in order to generate `walls_with_openings`.  
- **Single-Use Processing:** Repeating completed steps (e.g., `cut_openings` after `walls_with_openings` is already present) voids the candidate.  
- **Publication Trigger:** `publish` is only valid when all required artifacts (`walls_with_openings`) are in the confirmed inventory.  

**Unresolved Cases:**  
- **Alternative Path:** Could `split_axes` or `stitch_sheets` be used to infer wall openings without `resolve_door_positions`? The evidence does not rule this out, as the trajectory relies solely on `trace_rooms` and `resolve_door_positions`.  
- **Resource Constraints:** The final `publish` step consumed 9 work units, leaving 3 unused, but the rules allow leftover resources without affecting validity.  

**Evidence-Ruled-Out Possibilities:**  
- **Missing Calibration:** `calibrate_east_sheet` or `calibrate_west_sheet` were not needed, as `metric_mosaic` and `assembled_plan` were already in the inventory.  
- **Unnecessary Steps:** `extrude_walls` or `weld_endpoints` were not required, as `wall_solids` and `wall_network` were pre-existing.  

**Applicability:**  
This sequence is valid for deliverables requiring scheduled openings in walls, provided `room_boundaries` and `door_positions` are explicitly resolved.
