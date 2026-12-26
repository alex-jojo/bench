---
name: dependency-fp12-r13
description: |
  Provisional Skill: Sequential Wall Preparation for Openings
---

### Provisional Skill: Sequential Wall Preparation for Openings

**Supported Rule**:  
To produce `walls_with_openings`, the following sequence must be executed:  
1. **`build_wall_footprints`** (to establish foundational wall structures)  
2. **`extrude_walls`** (to generate full-height wall solids)  
3. **`resolve_door_positions`** (to locate openings in model coordinates)  
4. **`cut_openings`** (to apply openings to wall solids)  

**Applicability**:  
This sequence is valid when the starting inventory includes `assembled_plan`, `metric_mosaic`, `room_boundaries`, `split_axes`, `wall_axes`, and `wall_network` (as in trajectory R13). It ensures all prerequisites for `cut_openings` (e.g., `door_positions`, `wall_solids`) are met through prior steps.  

**Unresolved Cases**:  
- **Alternative Order**: Could `resolve_door_positions` be executed earlier if `wall_solids` were pre-existing? The evidence does not test this, so it remains unconfirmed.  
- **Redundancy**: `build_wall_footprints` may not be strictly necessary if `wall_network` (from starting stock) already implies foundational walls, but the trajectory’s success validates its inclusion.  

**Citation**:  
Trajectory `R13` (FP12) demonstrates this sequence achieving `walls_with_openings` with task success. The process score increments linearly, confirming each step contributes to the required output.  

**Note**: This rule is context-specific to workflows where `walls_with_openings` depends on calibrated plans and resolved door positions. Other workflows may require adjustments.
