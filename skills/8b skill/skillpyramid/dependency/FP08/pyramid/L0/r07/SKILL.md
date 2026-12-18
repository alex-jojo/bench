---
name: dependency-fp08-r07
description: |
  Skill: Resolving Door Positions Requires Wall Solids
---

### Skill: Resolving Door Positions Requires Wall Solids  
**Supported Rule**: To generate `door_positions`, the `resolve_door_positions` tool must be applied after `extrude_walls` has produced `wall_solids`.  
**Applicability**: This rule applies when the target deliverable is `door_positions` and the inventory includes `wall_solids` but not `door_positions`.  
**Unresolved Case**: The trajectory omitted `resolve_door_positions`, leading to a failed publication. This does not definitively prove `resolve_door_positions` is always required, but the evidence rules out alternative paths in this instance.  
**Citation**: Trajectory `R07` (FP08) shows `wall_solids` was created but `door_positions` was absent at submission. The `publish` step failed due to missing required output.  

**Alternative Explanations**:  
- If `door_positions` could be inferred from `assembled_plan` or `metric_mosaic`, this step might be redundant. However, no tool in the context produces `door_positions` directly from these outputs.  
- The absence of `resolve_door_positions` in the trajectory confirms it is a critical missing step for this task.
