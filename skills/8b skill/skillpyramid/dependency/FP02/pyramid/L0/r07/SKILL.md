---
name: dependency-fp02-r07
description: |
  Skill: Resolving Door Positions Requires Wall Network
---

### Skill: Resolving Door Positions Requires Wall Network  
**Supported Rule**: To generate `door_positions`, the `resolve_door_positions` tool must be executed after `weld_endpoints` (to ensure `wall_network` is available).  
**Applicability**: This rule applies when the target output is `door_positions` and `wall_network` exists in the inventory.  
**Unresolved Case**: The trajectory failed to call `resolve_door_positions`, confirming that its absence invalidates the deliverable. No alternative tool produces `door_positions`.  
**Observations**:  
- Trajectory R07 failed at `publish` due to missing `door_positions` (step 4).  
- `wall_network` was present (step 2), but `resolve_door_positions` was never invoked.  
- The error rules out skipping `resolve_door_positions` when `wall_network` exists.  
**Provisional Skill**: Always execute `resolve_door_positions` after `weld_endpoints` to ensure `door_positions` is available for submission.
