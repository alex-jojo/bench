---
name: dependency-fp12-r01
description: |
  Provisional Skill: Door Position Resolution Dependency
---

### Provisional Skill: Door Position Resolution Dependency  
**Rule**: To deliver `door_positions`, the sequence `calibrate_mosaic → extract_wall_axes → split_intersections → weld_endpoints → trace_rooms → resolve_door_positions` must execute in order, ensuring spatial alignment of walls and rooms.  
**Applicability**: Valid for trajectories where `assembled_plan` and `source_sheets` are starting stock, and the target requires `door_positions`.  
**Untested Possibility**: Alternative paths (e.g., skipping `trace_rooms` or using `build_wall_footprints` instead of `extract_wall_axes`) might also yield valid `door_positions` in different contexts.  
**Evidence Rules Out**: Reordering steps like `split_intersections` before `extract_wall_axes` or omitting `calibrate_mosaic` would leave critical spatial references missing, as seen in R01’s successful flow.  
**Preserved Alternative**: If `wall_solids` or `wall_network` are already present, steps like `extract_wall_axes` might be skipped, but this requires inventory validation.  
**Citation**: Trajectory R01 (steps 1–7) demonstrates this dependency, with `resolve_door_positions` completing the final required output for publication.
