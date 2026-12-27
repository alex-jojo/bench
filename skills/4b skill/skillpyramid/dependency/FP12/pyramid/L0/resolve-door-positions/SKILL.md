---
name: resolve-door-positions
description: |
  **Skill Output**
---

The trajectory confirms that the required output `door_positions` was successfully generated via the sequence:  
1. **Calibrate the assembled drawing** (`calibrate_mosaic`) → `metric_mosaic`  
2. **Extract wall axes** (`extract_wall_axes`) → `wall_axes`  
3. **Split intersections** (`split_intersections`) → `split_axes`  
4. **Weld endpoints** (`weld_endpoints`) → `wall_network`  
5. **Trace rooms** (`trace_rooms`) → `room_boundaries`  
6. [reuse skill: resolve-door-positions | when: wall_axes, room_boundaries, wall_network available | provides: door_positions]  
7. **Publish** (`publish`) → task accepted.  

**Supported Rules:**  
- The `resolve-door-positions` tool is necessary to generate `door_positions` when wall axes, room boundaries, and wall networks are available.  
- Publication (`publish`) is valid only when all required outputs (`door_positions`) are in the confirmed inventory.  

**Untested Possibility:** Could `door_positions` be derived without resolving openings (e.g., via direct measurement tools)?  
**Evidence Rules Out:** No alternative path exists for `door_positions` in this instance, as the trajectory’s steps are the only valid sequence to produce it.  

**Alternative Explanations:**  
- The order of `split_intersections` and `weld_endpoints` could vary, but their combined effect on `wall_network` is critical for `resolve-door-positions`.  
- `calibrate_mosaic` is essential for aligning fragments, ensuring `door_positions` are in model coordinates.  

**Trajectory ID:** `R01`  
**Observations:** All steps completed without failure, and `door_positions` were accepted in submission.
