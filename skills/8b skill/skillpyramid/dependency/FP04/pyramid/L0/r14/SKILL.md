---
name: dependency-fp04-r14
description: |
  Skill: Wall Openings Workflow
---

### Skill: Wall Openings Workflow  
**Supported Rule**: To produce `walls_with_openings`, first extrude walls (`extrude_walls`) to generate `wall_solids`, then resolve door positions (`resolve_door_positions`) to determine openings, and finally cut openings (`cut_openings`).  
**Applicability**: Valid for tasks requiring scheduled openings in wall solids, given `wall_solids` and `door_positions` as prerequisites.  
**Unresolved Cases**: The inclusion of `trace_rooms` in the trajectory (which produces `room_boundaries`) is not strictly required here, but may be an alternative path in other contexts. This instance does not confirm or refute its necessity.  
**Observations**:  
- **Trajectory R14** successfully achieved the goal by following `extrude_walls → resolve_door_positions → cut_openings`.  
- **Evidence rules out**: Reordering (e.g., `cut_openings` before `resolve_door_positions`) or omitting `extrude_walls`.  
- **Alternative**: `trace_rooms` might be used in other workflows but is not critical for this specific deliverable.
