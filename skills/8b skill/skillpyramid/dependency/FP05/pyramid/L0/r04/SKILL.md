---
name: dependency-fp05-r04
description: |
  Skill: **Extrude Walls Before Cutting Openings**
---

### Skill: **Extrude Walls Before Cutting Openings**  
**Supported Rule**: To produce `walls_with_openings`, the intermediate output `wall_solids` must first be generated via `extrude_walls`, and `door_positions` must be resolved via `resolve_door_positions`.  
**Applicability**: This rule applies when the target output is `walls_with_openings` and the inventory lacks `wall_solids` or `door_positions`.  
**Unresolved Case**: If `wall_solids` is already present (e.g., from prior steps), `cut_openings` could be applied directly. However, the evidence here rules out skipping `extrude_walls` in this instance.  
**Cited Observations**:  
- Trajectory R04 failed to call `extrude_walls` or `cut_openings`, leaving `walls_with_openings` absent at submission.  
- `door_positions` was generated but unused, indicating a missing dependency chain.  
**Alternative Explanation**: If `wall_solids` were already available in the starting stock, `cut_openings` might be valid without `extrude_walls`. However, the starting stock listed `wall_network` and `split_axes` but not `wall_solids`, confirming `extrude_walls` was required.
