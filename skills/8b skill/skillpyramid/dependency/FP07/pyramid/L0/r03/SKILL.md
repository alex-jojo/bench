---
name: dependency-fp07-r03
description: |
  Skill: Resolving Door Positions via `resolve_door_positions`
---

### Skill: Resolving Door Positions via `resolve_door_positions`  
**Supported Rule**: When the target output is `door_positions` and the inventory includes `wall_network`, `room_boundaries`, and `assembled_plan`, use `resolve_door_positions` to generate the required output.  
**Applicability**: Valid in trajectories where intermediate steps (e.g., `split_intersections`, `weld_endpoints`, `trace_rooms`, `build_wall_footprints`) have already produced `wall_network`, `room_boundaries`, and `assembled_plan`.  
**Unresolved Cases**:  
- **Alternative Path**: Could `door_positions` be derived without `wall_network` (e.g., via `wall_solids` or `cut_openings`)? The evidence does not rule this out, as the trajectory only demonstrates one valid path.  
- **Dependency Scope**: The necessity of `assembled_plan` for `resolve_door_positions` is inferred here but not explicitly stated in the tool descriptions.  

**Citation**: Trajectory `R03` (FP07) shows `resolve_door_positions` succeeds when `wall_network`, `room_boundaries`, and `assembled_plan` are present. No failures or conflicting paths are observed.  

**Note**: This skill is provisional and applies only to the recorded conditions. Other workflows may exist but are not tested here.
