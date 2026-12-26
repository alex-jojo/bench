---
name: dependency-fp05-r10
description: |
  Skill: Avoid trace_rooms in wall opening workflows
---

### Skill: Avoid trace_rooms in wall opening workflows  
**Supported Rule**: When the target is `walls_with_openings`, the sequence must include `extrude_walls` (to generate `wall_solids`) and `resolve_door_positions` (to locate openings) before `cut_openings`.  
**Applicability**: This rule applies when the starting stock includes `east_metric`, `source_sheets`, and `west_metric` but excludes `wall_solids` or `door_positions`.  
**Unresolved Case**: If `trace_rooms` is accidentally included, it may void the candidate (as seen in trajectory R10), but this does not confirm `trace_rooms` is universally invalid. It may be required in alternative workflows (e.g., for room-based alignment).  
**Citation**: Trajectory R10 failed at `trace_rooms` (step 5), confirming that its inclusion is incompatible with the target `walls_with_openings` in this instance.
