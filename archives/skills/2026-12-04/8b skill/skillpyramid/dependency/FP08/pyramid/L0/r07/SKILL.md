---
name: dependency-fp08-r07
description: |
  Skill: Door Position Resolution Dependency
---

### Skill: Door Position Resolution Dependency  
**Supported Rule**: To deliver `door_positions`, the tool `resolve_door_positions` must be executed **before** `publish`, and it requires `wall_solids` or `wall_axes` as input.  
**Applicability**: This rule applies when the target output is `door_positions` and the inventory lacks this artifact.  
**Unresolved Case**: The trajectory failed to include `resolve_door_positions`, leaving `door_positions` ungenerated. This does not confirm a universal requirement (e.g., `resolve_door_positions` might sometimes be redundant), but the evidence rules out its absence in this instance.  
**Citation**: Trajectory `R07` (FP08) shows `publish` was called without `door_positions` in the inventory, despite `wall_solids` being available. This validates that `resolve_door_positions` is a missing prerequisite for the deliverable.  

**Alternative Explanation**: If `door_positions` were derived from `assembled_plan` or `metric_mosaic` via an unlisted tool, the failure might stem from tool omission. However, the absence of `door_positions` in the final inventory confirms the necessity of `resolve_door_positions` in this context.
