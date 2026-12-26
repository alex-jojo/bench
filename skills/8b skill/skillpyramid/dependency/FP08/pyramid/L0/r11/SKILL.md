---
name: dependency-fp08-r11
description: |
  Skill: Resolving Door Positions Requires Cut Openings
---

### Skill: Resolving Door Positions Requires Cut Openings  
**Supported Rule**: To generate `door_positions`, the intermediate output `walls_with_openings` must first be created via `cut_openings`. This step is critical in this instance, as the trajectory demonstrates failure when `cut_openings` is omitted.  

**Applicability**:  
- **Required in this case**: The `resolve_door_positions` tool failed in trajectory R11 because `walls_with_openings` was absent from the inventory. The starting stock and prior steps (e.g., `extrude_walls`) did not include this dependency.  
- **Untested possibility**: Could `resolve_door_positions` theoretically work without `walls_with_openings`? The evidence rules this out here, as the tool’s failure confirms the necessity of the intermediate output.  

**Unresolved Cases**:  
- **Alternative explanation**: If `walls_with_openings` were implicitly derived from other steps (e.g., `split_intersections` or `stitch_sheets`), this might bypass `cut_openings`. However, the trajectory’s failure and the tool’s explicit dependency on openings (as per its description) invalidate this.  
- **Generalization caution**: This rule applies to this instance but does not establish an absolute "always" rule. Other workflows might have different dependencies.  

**Citation**: Trajectory R11’s failure (step 4) confirms the necessity of `cut_openings` for `resolve_door_positions`. The absence of `walls_with_openings` in the inventory directly caused the voided candidate.
