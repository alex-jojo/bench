---
name: dependency-fp10-r03
description: |
  Skill: Floor Slab Construction Sequence
---

### Skill: Floor Slab Construction Sequence  
**Applicability**: When starting with `assembled_plan`, `metric_mosaic`, `source_sheets`, and `wall_axes`, the sequence `split_intersections → weld_endpoints → trace_rooms → build_floor_slabs` is required to produce `floor_slabs` for publication.  
**Observations**:  
- Trajectory R03 confirms this sequence works:  
  - `split_intersections` (step 1) and `weld_endpoints` (step 2) create `split_axes` and `wall_network`, enabling `trace_rooms` (step 3) to generate `room_boundaries`.  
  - `build_floor_slabs` (step 4) directly produces the required output `floor_slabs`, which is then published (step 5).  
- **Untested Possibility**: Alternative paths (e.g., skipping `split_intersections` or `trace_rooms`) might exist but are not validated here.  
- **Ruled Out**: Missing steps like `split_intersections` or `trace_rooms` would prevent `floor_slabs` generation, as shown by the trajectory’s dependency chain.  
**Note**: This sequence is confirmed for the given context but does not establish a universal rule. Other workflows may vary based on starting stock or deliverable requirements.
