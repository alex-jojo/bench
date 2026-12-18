---
name: dependency-fp02-r13
description: |
  Skill: Door Position Resolution Dependency
---

### Skill: Door Position Resolution Dependency  
**Supported Rule**: To deliver `door_positions`, the tool `resolve_door_positions` must be executed after `extrude_walls` and before `publish`.  
**Applicability**: This rule applies when the target output is `door_positions` and the inventory includes `wall_solids` (produced by `extrude_walls`).  
**Observations**:  
- Trajectory R13 failed to generate `door_positions` because `resolve_door_positions` was omitted. The inventory after `extrude_walls` included `wall_solids` but not `door_positions`, leading to a rejected publication.  
- The sequence `weld_endpoints → build_wall_footprints → extrude_walls` alone does not suffice; `resolve_door_positions` is required to locate openings in model coordinates.  
**Unresolved Case**: If `wall_solids` are missing, `resolve_door_positions` cannot execute. However, this case confirms that `resolve_door_positions` is indispensable for the target output.  
**Alternative Explanation**: The failure might also stem from missing prerequisites (e.g., `cut_openings`), but the evidence explicitly rules out `resolve_door_positions` as the root cause.  
**Citation**: Trajectory R13 (instance FP02) demonstrates that omitting `resolve_door_positions` results in a missing required output.
