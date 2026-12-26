---
name: dependency-fp03-r20
description: |
  Provisional Skill:
---

### Provisional Skill:  
**Sequence for Floor Slab Generation**  
To produce `floor_slabs`, first execute `weld_endpoints` to create `wall_network`, then `trace_rooms` to derive `room_boundaries`, and finally invoke `build_floor_slabs`. Publication is valid once `floor_slabs` is in the inventory.  

### Observations & Applicability:  
- **Supported by Trajectory R20**: The steps `weld_endpoints` → `trace_rooms` → `build_floor_slabs` → `publish` directly produced the required output `floor_slabs` with a successful task outcome (`task_success`: true).  
- **Dependencies Established**:  
  - `weld_endpoints` (produces `wall_network`) and `trace_rooms` (produces `room_boundaries`) are prerequisites for `build_floor_slabs`.  
  - `floor_slabs` is only generated after these intermediate steps.  
- **Rules Out Alternatives**:  
  - No other tool in the inventory (e.g., `calibrate_mosaic`, `cut_openings`, etc.) produces `floor_slabs` directly.  
  - Reordering steps (e.g., skipping `trace_rooms`) would leave `room_boundaries` missing, invalidating `build_floor_slabs`.  

### Unresolved Cases:  
- **Alternative Path**: If `room_boundaries` were derived from a different tool (e.g., `extract_wall_axes`), could `build_floor_slabs` still succeed? The evidence does not address this, so it remains untested.  
- **Edge Case**: If `wall_network` is missing, `build_floor_slabs` would fail, but this is already ruled out by the trajectory’s success.  

This skill applies to instances where `floor_slabs` is the target output and the starting inventory includes `assembled_plan`, `split_axes`, `wall_axes`, and calibrated fragments (`east_metric`, `west_metric`).
