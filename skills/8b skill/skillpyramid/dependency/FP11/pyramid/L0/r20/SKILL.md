---
name: dependency-fp11-r20
description: |
  Skill: Room Boundary Tracing and Floor Slab Construction
---

### Skill: Room Boundary Tracing and Floor Slab Construction  
**Supported Rule**: To generate `floor_slabs`, the intermediate output `room_boundaries` must be produced via `trace_rooms` when not already present in the starting stock. This is inferred from the trajectory where `trace_rooms` (step 3) directly precedes `build_floor_slabs` (step 4), and `room_boundaries` appears in `available_outputs` only after `trace_rooms` completes.  

**Applicability**: This sequence applies when the starting inventory lacks `room_boundaries` and the target requires `floor_slabs`. The tools `trace_rooms` and `build_floor_slabs` must be used in this order under these conditions.  

**Unresolved Case**: If `room_boundaries` were already present in the starting stock (e.g., from a prior operation), `trace_rooms` might be unnecessary. However, this trajectory does not test such a scenario.  

**Cited Evidence**:  
- Trajectory R20: `trace_rooms` (step 3) produces `room_boundaries`, which is then consumed by `build_floor_slabs` (step 4).  
- `room_boundaries` is not listed in the starting_stock, confirming its necessity to trace.  

**Alternative Explanation**: While `trace_rooms` is the method used here, other tools (e.g., `split_intersections` or `weld_endpoints`) could hypothetically contribute to defining room boundaries in different contexts. However, this instance does not explore such alternatives.
