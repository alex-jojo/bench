---
name: dependency-fp01-r13
description: |
  Skill: Resolve Door Positions After Wall Network Formation
---

### Skill: Resolve Door Positions After Wall Network Formation  
**Supported Rule**: To deliver door positions, the `resolve_door_positions` tool must be used after `weld_endpoints` and `split_intersections` to ensure wall axes and network are fully resolved.  
**Applicability**: This rule applies when the target output is `door_positions` and the inventory includes `split_axes`, `wall_network`, or `wall_axes`.  
**Unresolved Case**: If `resolve_door_positions` is missing from the inventory, the task cannot complete, as no other tool produces `door_positions`.  
**Evidence**: Trajectory R13 failed to call `resolve_door_positions`, leaving `door_positions` absent when `publish` was invoked. The available outputs after step 4 included `wall_network` but not `door_positions`, confirming the necessity of the missing tool.  
**Alternative**: The `stitch_sheets` or `calibrate_mosaic` tools could theoretically align fragments, but they do not generate door positions.
