---
name: dependency-fp04-r13
description: |
  Skill: Door Position Resolution Dependency
---

### Skill: Door Position Resolution Dependency  
**Supported Rule**: To deliver `door_positions`, the `resolve_door_positions` tool must be executed after `weld_endpoints` or `extrude_walls` to ensure wall solids/axes are available.  
**Applicability**: Required when `door_positions` is a target output and `split_axes`, `wall_network`, or `wall_solids` exist in the inventory.  
**Unresolved Case**: If `resolve_door_positions` is skipped, `publish` fails due to missing `door_positions` (as seen in trajectory R13).  
**Citation**: Trajectory R13’s failed publish confirms `door_positions` was absent, while `wall_solids` existed but were insufficient for door placement.  
**Alternative**: Could `cut_openings` suffice without `resolve_door_positions`? Evidence rules this out, as `cut_openings` requires explicit door coordinates.
