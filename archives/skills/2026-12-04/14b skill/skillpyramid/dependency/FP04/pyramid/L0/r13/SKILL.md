---
name: dependency-fp04-r13
description: |
  Provisional Skill: Resolve Door Positions Before Submission
---

### Provisional Skill: Resolve Door Positions Before Submission

**Supported Rule**:  
To deliver door positions in model coordinates, the `resolve_door_positions` tool must be executed to generate the `door_positions` output. This step is required for submission via `publish`, as the terminal outcome shows that attempting to publish without `door_positions` results in rejection.

**Applicability**:  
- **Observed Conditions**: In trajectory R13, the `publish` action failed because `door_positions` was not in the confirmed inventory. The available outputs after step 4 included `room_boundaries` but not `door_positions`, indicating that `resolve_door_positions` was never invoked.  
- **Required Input**: The `resolve_door_positions` tool likely depends on prior wall-related outputs (e.g., `wall_solids` or `wall_network`), which were produced in steps 3 and 1, respectively.  

**Untested Possibility vs. Ruled-Out Cases**:  
- **Ruled Out**: The evidence confirms that `door_positions` cannot be generated without explicitly calling `resolve_door_positions`. Other tools (e.g., `trace_rooms`, `extrude_walls`) do not produce this output.  
- **Untested**: The exact timing of `resolve_door_positions` relative to other steps (e.g., whether it should precede or follow `trace_rooms`) remains unresolved.  

**Action Plan**:  
1. Use `resolve_door_positions` after ensuring dependencies like `wall_solids` or `wall_network` are available.  
2. Confirm `door_positions` is in the inventory before invoking `publish`.  

**Cited Trajectory**: R13 (failed submission due to missing `door_positions`).
