---
name: dependency-fp08-r11
description: |
  Skill: Resolving Door Positions Requires Walls with Openings
---

### Skill: Resolving Door Positions Requires Walls with Openings  
**Supported Rule**: The `resolve_door_positions` tool requires the `walls_with_openings` output to function successfully. This dependency is inferred from the failure of `resolve_door_positions` in trajectory R11, where `walls_with_openings` was absent from the inventory.  

**Applicability**: This rule applies when the target deliverable is `door_positions`, and the workflow includes `resolve_door_positions` as a step. It mandates that `cut_openings` must be executed prior to `resolve_door_positions` to generate `walls_with_openings`.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `resolve_door_positions` operate with alternative inputs (e.g., `wall_solids` and `split_axes`)? The evidence rules this out in this instance, as the failure occurred despite these outputs being present.  
- **Alternative Explanation**: If `walls_with_openings` is not explicitly required, the failure might stem from missing intermediate steps (e.g., `trace_rooms` or `extract_wall_axes`). However, the trajectory’s failure directly correlates with the absence of `walls_with_openings`, making this the most plausible explanation.  

**Citation**: Trajectory R11 (step 4) shows `resolve_door_positions` failing with `candidate_void` when `walls_with_openings` was not in the inventory. This establishes the necessity of `walls_with_openings` for the tool’s success.  

**Note**: This rule is provisional and applies to the instance’s context. Other workflows may require different dependencies.
