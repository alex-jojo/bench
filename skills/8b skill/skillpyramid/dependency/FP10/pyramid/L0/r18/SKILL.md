---
name: dependency-fp10-r18
description: |
  Skill: Wall Openings Workflow
---

### Skill: Wall Openings Workflow  
**Supported Rule**: To deliver walls with scheduled openings, execute `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish` in sequence.  
**Applicability**: Valid when starting_stock includes `assembled_plan`, `metric_mosaic`, `room_boundaries`, `split_axes`, `wall_axes`, and `wall_network`. Requires `work_units` ≥ 8 and `remaining_calls` ≥ 5 for this trajectory.  
**Unresolved Case**: The sequence assumes door positions are derived from `resolve_door_positions` after wall solids are extruded. Alternative workflows might prioritize calibrating fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) first, but this instance’s success rules out such deviations.  
**Evidence**: Trajectory R18’s process_score (1.0) confirms the workflow’s validity here. Repeating steps or omitting `resolve_door_positions` would void the candidate, as observed in step 4’s output.  
**Caveat**: This sequence is provisional; other instances may require adjustments (e.g., calibrating sheets before extrusion).
