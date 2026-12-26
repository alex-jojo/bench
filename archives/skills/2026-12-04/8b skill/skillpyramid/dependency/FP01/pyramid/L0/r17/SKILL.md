---
name: dependency-fp01-r17
description: |
  Skill: **Necessary Processing Sequence for Wall Openings**
---

### Skill: **Necessary Processing Sequence for Wall Openings**  
**Supported Rule**: To produce `walls_with_openings`, the steps `extrude_walls` and `resolve_door_positions` must precede `cut_openings`.  
**Applicability**: This rule applies when the target deliverable requires scheduled openings in wall solids, and the inventory lacks `walls_with_openings` or `door_positions`.  

**Observations**:  
- Trajectory R17 failed to publish because `walls_with_openings` was never generated. The available outputs included `split_axes`, `wall_axes`, and `assembled_plan`, but critical prerequisites like `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`) were missing.  
- The `cut_openings` tool, which produces `walls_with_openings`, was not executed in this trajectory.  

**Ruled Out**:  
- Skipping `extrude_walls` and `resolve_door_positions` prevents `cut_openings` from completing, as these steps provide the wall solids and door positions required for openings.  

**Untested Possibility**:  
- Could `resolve_door_positions` be executed before `extrude_walls`? The evidence does not confirm or deny this, as the trajectory did not attempt such an order.  

**Preserved Alternative**:  
- If `wall_solids` were already present from an external source, `resolve_door_positions` and `cut_openings` might proceed without `extrude_walls`. However, this scenario is not validated by the recorded trajectory.  

**Citation**: Trajectory R17 (FP01) demonstrates that omitting `extrude_walls` and `resolve_door_positions` leads to a failed publication, confirming their necessity in the sequence.
