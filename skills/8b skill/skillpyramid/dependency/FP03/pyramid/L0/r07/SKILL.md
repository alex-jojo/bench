---
name: dependency-fp03-r07
description: |
  Skill: **Floor Slab Construction Dependency**
---

### Skill: **Floor Slab Construction Dependency**
**Supported Rule**: To fulfill the target of delivering floor slabs for enclosed rooms, the `build_floor_slabs` tool must be executed **after** wall-related operations (e.g., `extract_wall_axes`, `extrude_walls`, or `trace_rooms`) to ensure room boundaries are defined.  
**Applicability**: This rule applies when the inventory lacks `floor_slabs` and the target requires them, as seen in trajectory `R07` (FP03). The failure in `R07` directly correlates to omitting `build_floor_slabs`, which was not executed in the steps.  
**Unresolved Cases**:  
- **Untested Possibility**: Could `trace_rooms` or `weld_endpoints` precede `build_floor_slabs`? The evidence does not confirm or deny this ordering.  
- **Ruled Out**: The absence of `floor_slabs` in the final inventory (step 4 of `R07`) definitively rules out completing the task without explicitly invoking `build_floor_slabs`.  
**Preserved Alternative**: The workflow might require additional steps (e.g., `resolve_door_positions` or `cut_openings`) before `build_floor_slabs`, but this is not validated by the provided trajectory.
