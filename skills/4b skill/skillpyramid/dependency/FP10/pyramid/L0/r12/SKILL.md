---
name: dependency-fp10-r12
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The sequence of operations `trace_rooms`, `build_wall_footprints`, `extrude_walls`, and `cut_openings` reliably produces `walls_with_openings` when executed in order, given the starting inventory includes `assembled_plan`, `door_positions`, and `split_axes`.  

**Observed Conditions:**  
- `trace_rooms` identifies room boundaries, enabling accurate wall placement.  
- `build_wall_footprints` and `extrude_walls` generate wall solids, which are prerequisites for `cut_openings`.  
- `cut_openings` successfully modifies wall solids using scheduled openings (from `door_positions`), yielding the required output `walls_with_openings`.  

**Untested Possibility vs. Ruled-Out Cases:**  
- **Untested:** Could `split_axes` or `wall_axes` be used to directly define openings instead of `door_positions`? The trajectory relies on `door_positions`, but no evidence confirms or denies alternative axis-based methods.  
- **Ruled Out:** Repeating `extrude_walls` after `cut_openings` is invalid (per rules), as processing is single-use. Similarly, omitting `trace_rooms` would leave room boundaries undefined, invalidating subsequent wall placement.  

**Alternative Explanations:**  
- `stitch_sheets` or `calibrate_mosaic` were not used, but the required output was achieved via standard wall processing.  
- `weld_endpoints` or `resolve_door_positions` could have been interleaved, but the trajectory’s order was sufficient.  

**Applicability:**  
This skill applies to work orders requiring wall solids with scheduled openings, provided the starting inventory includes room boundaries and door positions.
