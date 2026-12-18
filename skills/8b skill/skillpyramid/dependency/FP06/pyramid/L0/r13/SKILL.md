---
name: dependency-fp06-r13
description: |
  Provisional Skill: Door Position Resolution Dependency
---

### Provisional Skill: Door Position Resolution Dependency  
**Supported Rule**: To deliver the required `door_positions` output, the `resolve_door_positions` tool must be executed after generating `wall_solids`.  
**Applicability**: This rule applies when the target deliverable requires model-coordinate door placements and `wall_solids` exist in the inventory.  
**Observations**:  
- Trajectory R13 failed to produce `door_positions`, despite completing `wall_solids` (step 3).  
- The `resolve_door_positions` tool (which produces `door_positions`) was absent from the steps, indicating a missing dependency.  
- The publication rejection (step 4) confirms `door_positions` was not available in the final inventory.  

**Unresolved Case**:  
- **Alternative Explanation**: Could `door_positions` be derived from an unlisted tool or intermediate output (e.g., `split_axes` or `metric_mosaic`)? The evidence does not rule this out, as the trajectory did not test this possibility.  
- **Tested Possibility**: The absence of `resolve_door_positions` in the steps directly rules out its omission as the cause of the failure.  

**Actionable Insight**: Future workflows must include `resolve_door_positions` after `extrude_walls` to ensure `door_positions` is available for submission.
