---
name: dependency-fp11-r15
description: |
  Skill: **Resolve Door Positions Before Publication**
---

### Skill: **Resolve Door Positions Before Publication**  
**Supported Rule**: The `resolve_door_positions` tool must be executed prior to `publish` to ensure the required output `door_positions` is available.  
**Applicability**: This rule applies when the target deliverable explicitly requires `door_positions` (e.g., a "Door-position table" task) and the inventory lacks this output before submission.  
**Unresolved Cases**: If `door_positions` is not required, or if alternative methods (e.g., deriving positions from `wall_solids` or `assembled_plan`) are feasible, the rule may not apply.  

**Observations from Trajectory R15**:  
- The trajectory failed because `door_positions` was absent from `available_outputs` at submission.  
- Steps included `split_intersections`, `weld_endpoints`, `trace_rooms`, and `publish`, but omitted `resolve_door_positions`, which is the sole tool producing `door_positions`.  
- The evidence rules out skipping `resolve_door_positions` for this task, as the required output was missing.  

**Alternative Explanations**:  
- If `door_positions` could be inferred from other outputs (e.g., `wall_solids` or `assembled_plan`), this step might be unnecessary. However, the tool `resolve_door_positions` is explicitly designed for this purpose, making it the canonical solution.  
- The failure in R15 does not establish a universal "always" rule but confirms that omitting `resolve_door_positions` leads to rejection in this context.  

**Citation**: Trajectory R15 (instance FP11) demonstrates that `resolve_door_positions` is critical for meeting the "door-position table" deliverable.
