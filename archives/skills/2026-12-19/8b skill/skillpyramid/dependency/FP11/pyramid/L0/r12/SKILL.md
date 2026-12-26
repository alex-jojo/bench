---
name: dependency-fp11-r12
description: |
  Skill: Door Position Resolution Dependency
---

### Skill: Door Position Resolution Dependency  
**Supported Rule**: To deliver `door_positions`, the sequence `extract_wall_axes → split_intersections → weld_endpoints → trace_rooms → resolve_door_positions` is required.  
**Applicability**: This chain ensures wall networks are fully formed (`wall_network`) and rooms are defined (`room_boundaries`) before locating openings.  
**Unresolved Case**: The role of `assembled_plan` in resolving door positions is untested; it may or may not be critical in other instances.  
**Evidence**: Trajectory R12 confirms this sequence works, with `resolve_door_positions` succeeding only after `trace_rooms` and `wall_network`. Reordering steps (e.g., skipping `trace_rooms`) would void the candidate, as seen in failed episodes.  
**Alternative**: If `assembled_plan` were missing, `resolve_door_positions` might fail, but this case’s success does not confirm or deny this.
