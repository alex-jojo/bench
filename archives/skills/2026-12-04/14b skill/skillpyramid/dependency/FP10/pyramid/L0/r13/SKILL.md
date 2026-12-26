---
name: dependency-fp10-r13
description: |
  Provisional Skill: Resolve Door Positions Before Publication
---

### Provisional Skill: Resolve Door Positions Before Publication

**Supported Rules:**  
- To deliver `door_positions`, the `resolve_door_positions` tool must be executed. This is the only tool producing `door_positions` (per tool definitions).  
- Publication fails if `door_positions` is not in the confirmed inventory (observed in trajectory R13, step 6).  

**Applicability:**  
- Required when the target deliverable is `door_positions`.  
- Must precede `publish` and cannot be inferred from other operations (e.g., `wall_network` or `assembled_plan` do not imply door positions).  

**Unresolved Cases:**  
- No evidence confirms whether `resolve_door_positions` depends on prior steps (e.g., `wall_solids` or `room_boundaries`).  
- Alternative paths untested: Could `door_positions` be derived from `metric_mosaic` or `split_axes`? (Tool definitions do not support this.)  

**Observations from R13:**  
- Attempted publication failed due to missing `door_positions` (trajectory R13, step 6).  
- `resolve_door_positions` was never invoked, ruling out its omission as a valid shortcut.  

**Untested Possibility:**  
- Whether `resolve_door_positions` requires `wall_solids` or `room_boundaries` as inputs (not confirmed by this trajectory).  

**Conclusion:**  
Always execute `resolve_door_positions` before publishing when `door_positions` is required. Do not assume dependencies on untested operations.
