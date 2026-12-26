---
name: dependency-fp03-r12
description: |
  Build floor slabs using room boundaries derived from wall networks
---

### Provisional Skill: Building Floor Slabs Using Room Boundaries

**Supported Rules:**  
To produce `floor_slabs`, the following steps must be completed in sequence:  
1. **Split wall axes** (`split_intersections`) to resolve crossings.  
2. **Weld endpoints** (`weld_endpoints`) into a coherent wall network.  
3. [reuse skill: trace-rooms | when: wall_network is available | provides: room_boundaries]  
4. **Build floor slabs** (`build_floor_slabs`) using the traced room boundaries.  

**Applicability:**  
This sequence is valid under the recorded conditions where `wall_axes` (starting stock) and `assembled_plan` are available. The trajectory (R12) confirms that splitting intersections and welding endpoints are prerequisites for room tracing and subsequent slab construction.  

**Unresolved Cases:**  
- **Alternative Path:** If `wall_network` were already present without splitting axes, could `trace_rooms` bypass `split_intersections`? The evidence does not address this, as the trajectory explicitly uses `split_intersections` before `weld_endpoints`.  
- **Missing Inputs:** If `room_boundaries` were available externally, could `build_floor_slabs` proceed without `trace_rooms`? The observed trajectory rules this out, as `room_boundaries` are produced by `trace_rooms`.  

**Citation:**  
Trajectory R12 demonstrates that `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs` is required. The `floor_slabs` output depends on the room boundaries derived from the wall network, which necessitates prior axis splitting and endpoint welding.  

**Note:** This skill applies to cases with similar starting stocks (e.g., `wall_axes`, `assembled_plan`). Variations in input availability may alter the sequence.
