---
name: dependency-fp11-r20
description: |
  Provisional Skill: Room Floor Slab Workflow
---

### Provisional Skill: Room Floor Slab Workflow

**Supported Rule:**  
To deliver floor slabs for enclosed rooms, process wall axes by splitting intersections (`split_intersections`), weld endpoints to form a wall network (`weld_endpoints`), trace rooms to define boundaries (`trace_rooms`), then build floor slabs (`build_floor_slabs`). Submission (`publish`) is valid once `floor_slabs` is in the confirmed inventory.

**Applicability:**  
- **Required Dependencies:**  
  - `split_intersections` → `split_axes` (needed for `weld_endpoints`).  
  - `weld_endpoints` → `wall_network` (required for `trace_rooms`).  
  - `trace_rooms` → `room_boundaries` (essential for `build_floor_slabs`).  
- **Starting Stock:** Must include `wall_axes` (as in this case).  

**Unresolved Cases:**  
- **Untested Possibility:** Could `trace_rooms` bypass `split_intersections`/`weld_endpoints` if `wall_axes` are already networked?  
- **Evidence-Ruled Out:** Reusing incomplete `wall_axes` (without `split_intersections`) or skipping `trace_rooms` would fail to generate `room_boundaries`, which are explicitly required for `build_floor_slabs` (observed in trajectory R20).  

**Trajectory Support:**  
- **R20** confirms the sequence `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs` → `publish` succeeds.  
- **Alternative Explanations:** Not tested—e.g., whether `stitch_sheets` or `calibrate_mosaic` could indirectly influence this workflow.  

**Submission Condition:**  
Only valid when `floor_slabs` is confirmed, as per the work order's `required_output`.
