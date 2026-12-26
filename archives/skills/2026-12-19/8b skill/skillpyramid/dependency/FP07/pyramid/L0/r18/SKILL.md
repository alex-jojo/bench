---
name: dependency-fp07-r18
description: |
  Skill: **Room Tracing Precedes Floor Slab Construction**
---

### Skill: **Room Tracing Precedes Floor Slab Construction**  
**Supported Rule**: To generate `floor_slabs`, the operation `trace_rooms` must be executed after forming a coherent wall network (`wall_network`) via `split_intersections` and `weld_endpoints`, and after constructing wall footprints (`wall_footprints`).  
**Applicability**: This sequence is validated in trajectory R18 (FP07), where `trace_rooms` directly precedes `build_floor_slabs`, and all intermediate steps (splitting axes, welding endpoints, building wall footprints) are completed prior.  
**Unresolved Cases**:  
- **Untested Possibility**: Could `trace_rooms` be skipped if room boundaries are explicitly defined elsewhere?  
- **Ruled Out**: The evidence in R18 confirms that `build_floor_slabs` fails without `trace_rooms` (as `floor_slabs` is only produced after `trace_rooms` completes).  
**Alternative Explanation**: If `room_boundaries` were already available from a different process, `trace_rooms` might be redundant, but this is not tested here. The trajectory assumes `trace_rooms` is required for room identification.  

**Citation**: Trajectory R18 (steps 4–5) confirms `trace_rooms` → `build_floor_slabs` as a valid dependency chain.
