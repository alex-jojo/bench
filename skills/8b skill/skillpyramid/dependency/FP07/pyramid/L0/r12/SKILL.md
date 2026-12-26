---
name: dependency-fp07-r12
description: |
  Provisional Skill: Door Position Resolution Dependency
---

### Provisional Skill: Door Position Resolution Dependency  
**Supported Rule**: To generate `door_positions`, the sequence `extract_wall_axes → split_intersections → weld_endpoints → build_wall_footprints → trace_rooms → resolve_door_positions` must be executed in order. This chain ensures wall network integrity and room boundaries are defined before door placement.  
**Applicability**: Valid for trajectories where `assembled_plan`, `east_metric`, and `west_metric` are present in starting_stock.  
**Observations**:  
- Trajectory R12 successfully achieved `door_positions` via this sequence, with all intermediate steps producing required outputs (`wall_axes`, `split_axes`, `wall_network`, `wall_footprints`, `room_boundaries`).  
- The final `publish` action was accepted, confirming the deliverable met requirements.  
**Unresolved Cases**:  
- Alternative orderings (e.g., `trace_rooms` before `build_wall_footprints`) may or may not work; this trajectory does not test such possibilities.  
- No evidence rules out other dependencies (e.g., `calibrate_mosaic` or `extrude_walls`) for door position resolution.  
**Caveat**: This sequence is provisional; further testing is required to confirm universal validity.
