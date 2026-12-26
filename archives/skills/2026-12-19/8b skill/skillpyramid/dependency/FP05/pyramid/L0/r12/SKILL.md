---
name: dependency-fp05-r12
description: |
  Skill: Sequential Dependency for Floor Slabs Construction
---

### Skill: Sequential Dependency for Floor Slabs Construction  
**Supported Rule**:  
To produce `floor_slabs`, the following steps must be completed in sequence:  
1. `split_intersections` → 2. `weld_endpoints` → 3. `build_wall_footprints` → 4. `trace_rooms` → 5. `build_floor_slabs`.  
This sequence is inferred from trajectory **R12**, where these steps were executed in order and resulted in successful delivery of `floor_slabs`.  

**Observations**:  
- The trajectory confirms that `trace_rooms` (producing `room_boundaries`) is a prerequisite for `build_floor_slabs`.  
- `build_wall_footprints` is required before `trace_rooms`, as `wall_footprints` were generated prior to room boundary extraction.  
- `split_intersections` and `weld_endpoints` establish the wall network (`wall_network`), which underpins subsequent wall-related operations.  

**Untested Possibilities**:  
- Could `wall_network` alone suffice for `trace_rooms` without `build_wall_footprints`?  
- Might `split_intersections` be omitted if `wall_network` is already available?  

**Ruled Out Cases**:  
- `build_floor_slabs` cannot be executed without `trace_rooms` (as `room_boundaries` are explicitly required for floor slab creation in this instance).  
- Reordering steps (e.g., skipping `split_intersections`) would void the workflow, as evidenced by the irreversible failure of repeated operations in the rules.  

**Applicability**:  
This rule applies to instances where `assembled_plan`, `east_metric`, and `west_metric` are available as starting stock, and the target is to deliver `floor_slabs`. Alternative paths may exist, but this sequence is validated by the successful trajectory.
