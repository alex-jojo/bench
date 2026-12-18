---
name: dependency-fp11-r13
description: |
  Skill: Floor Slab Construction Sequence
---

### Skill: Floor Slab Construction Sequence  
**Supported Rule**: To produce `floor_slabs`, the sequence `weld_endpoints → trace_rooms → build_floor_slabs` is required.  
**Applicability**: Valid when `wall_network`, `room_boundaries`, and `floor_slabs` are the target outputs, and the starting inventory includes `assembled_plan`, `split_axes`, `wall_axes`, and calibration metrics (`east_metric`, `west_metric`).  
**Unresolved Cases**:  
- Alternative orderings (e.g., `trace_rooms` before `weld_endpoints`) may fail if `wall_network` is missing.  
- If `room_boundaries` are already available externally, `trace_rooms` might be skipped, but this is untested.  
**Cited Evidence**: Trajectory `R13` confirms success with the stated sequence, but does not rule out other valid workflows.  

**Observations**:  
- `weld_endpoints` (step 1) generates `wall_network`, enabling `trace_rooms` (step 2) to produce `room_boundaries`.  
- `build_floor_slabs` (step 3) requires `room_boundaries` as input, validated by the final `floor_slabs` output.  
- The sequence avoids redundant steps (e.g., no need to re-calibrate fragments or extrude walls).  

**Excluded Possibility**:  
- The trajectory rules out building `floor_slabs` without `room_boundaries` or `wall_network`, as those outputs are prerequisites.  
- Reusing unprocessed outputs (e.g., `assembled_plan` directly) is invalid, as shown by the step-by-step dependency chain.
