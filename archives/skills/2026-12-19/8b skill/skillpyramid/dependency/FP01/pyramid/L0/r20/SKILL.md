---
name: dependency-fp01-r20
description: |
  Skill: Floor Slab Construction Sequence
---

### Skill: Floor Slab Construction Sequence  
**Supported Rule**: To deliver `floor_slabs`, the sequence `weld_endpoints → trace_rooms → build_floor_slabs` is required.  
- **Applicability**: Valid when `wall_network` (from `weld_endpoints`) and `room_boundaries` (from `trace_rooms`) are prerequisites for `build_floor_slabs`.  
- **Observations**:  
  - Trajectory `R20` confirms this sequence works: `weld_endpoints` produces `wall_network`, enabling `trace_rooms` to generate `room_boundaries`, which then allows `build_floor_slabs` to create `floor_slabs` (step 3).  
  - The starting stock included `wall_axes` and `split_axes`, but `wall_network` was explicitly generated via `weld_endpoints`, indicating it is a necessary intermediate step.  
- **Unresolved Case**: If `wall_network` is already present (e.g., from prior steps), could `trace_rooms` be skipped? The evidence does not test this, so it remains an alternative explanation.  
- **Excluded Possibility**: Skipping `weld_endpoints` would fail, as `trace_rooms` requires `wall_network` (observed in `R20`).  

**Citation**: Trajectory `R20` (steps 1–3) validates the sequence, while the final `publish` confirms `floor_slabs` meets the target.
