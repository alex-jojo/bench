---
name: dependency-fp08-r12
description: |
  Skill: Room Boundary Tracing Precedes Floor Slab Construction
---

### Skill: Room Boundary Tracing Precedes Floor Slab Construction  
**Supported Rule**: To produce `floor_slabs`, the operation `trace_rooms` (which generates `room_boundaries`) must be completed prior to `build_floor_slabs`.  
**Applicability**: This sequence is required when the starting inventory lacks explicit room boundaries, as observed in trajectory R12. The `trace_rooms` step ensures enclosed room definitions are available to guide slab creation.  
**Unresolved Case**: If room boundaries are already defined externally (e.g., via `assembled_plan`), this rule may not apply. The evidence does not confirm whether `room_boundaries` could be derived from other outputs like `metric_mosaic` or `split_axes`.  
**Cited Evidence**: Trajectory R12 shows `trace_rooms` (step 3) produces `room_boundaries` before `build_floor_slabs` (step 4) generates `floor_slabs`. The success of this sequence validates the dependency, but alternative paths (e.g., using `assembled_plan` directly) remain untested.
