---
name: dependency-fp03-r01
description: |
  Provisional Skill: Floor Slab Construction Workflow
---

### Provisional Skill: Floor Slab Construction Workflow  
**Supported Rule**: To deliver floor slabs for all enclosed rooms, the sequence `calibrate_west_sheet → stitch_sheets → extract_wall_axes → split_intersections → weld_endpoints → trace_rooms → build_floor_slabs` is required.  
**Applicability**: Valid when starting stock includes `east_metric` and `source_sheets`, and the target is `floor_slabs`.  
**Observations**:  
- The trajectory (R01) confirms that calibrating both fragments (`east_metric`, `west_metric`) and stitching them into `assembled_plan` is foundational.  
- Wall axis extraction (`wall_axes`) and splitting intersections (`split_axes`) precede welding endpoints (`wall_network`), which is necessary for room boundary tracing (`room_boundaries`).  
- `trace_rooms` directly enables `build_floor_slabs`, as evidenced by the successful output.  
**Unresolved Cases**:  
- Alternative orderings (e.g., `split_intersections` before `extract_wall_axes`) may exist but are untested.  
- The role of `source_sheets` beyond initial calibration is unspecified.  
**Rule Scope**: This sequence works for the recorded conditions but does not establish an absolute rule for all instances.
