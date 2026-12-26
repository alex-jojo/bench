---
name: dependency-fp04-r07
description: |
  Skill: Room Boundaries Required for Floor Slabs
---

### Skill: Room Boundaries Required for Floor Slabs  
**Applicability**: When the target deliverable is `floor_slabs`, the observation establishes that `trace_rooms` (producing `room_boundaries`) must precede `build_floor_slabs`. This is inferred from the failure of trajectory R07, where the absence of `room_boundaries` in the inventory prevented the required output from being generated.  

**Supported Rule**:  
- **Mandatory Dependency**: `trace_rooms` → `room_boundaries` → `floor_slabs`.  
- **Evidence**: Trajectory R07 failed to produce `floor_slabs` despite completing steps like `split_intersections`, `weld_endpoints`, and `extrude_walls`. The missing `room_boundaries` (from unexecuted `trace_rooms`) directly invalidated the final publication.  

**Unresolved Case**:  
- **Alternative Path**: Could `build_floor_slabs` be executed without `room_boundaries` in other contexts? The evidence does not rule this out, as this instance only demonstrates a failure due to missing dependencies.  

**Caveat**: A single failure does not confirm an "always" rule. However, the trajectory explicitly rules out generating `floor_slabs` without `room_boundaries` in this scenario.  

**Cited Trajectory**: R07 (failed publication due to missing `floor_slabs`).
