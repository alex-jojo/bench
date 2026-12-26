---
name: dependency-fp04-r06
description: |
  Skill: Resolving Door Positions Requires Wall Openings and Coordinates
---

### Skill: Resolving Door Positions Requires Wall Openings and Coordinates  
**Supported Rules**:  
1. **Door Position Resolution Dependency**: The `resolve_door_positions` tool (producing `door_positions`) is required to fulfill the target deliverable. This step cannot be omitted, as evidenced by the failed publication in trajectory R06.  
2. **Wall Structure Precondition**: `resolve_door_positions` depends on prior steps creating wall solids (`wall_solids`) or walls with openings (`walls_with_openings`), which are not directly produced in the trajectory. The absence of these outputs in the final inventory confirms this dependency.  
3. **Order of Operations**: The sequence `split_intersections → weld_endpoints → extrude_walls → cut_openings → resolve_door_positions` is implied as necessary, but the trajectory skips `extrude_walls` and `cut_openings`, leaving `door_positions` unattainable.  

**Unresolved Cases**:  
- **Alternative Path**: Could `resolve_door_positions` operate on `wall_footprints` (produced by `build_wall_footprints`) instead of `wall_solids`? The trajectory’s failure suggests this is invalid, but the evidence does not explicitly test this possibility.  
- **Calibration Role**: The presence of `metric_mosaic` (from `calibrate_mosaic`) might influence coordinate alignment, but its exact role in `resolve_door_positions` remains unexplored.  

**Citations**:  
- Trajectory R06’s failed publication confirms `door_positions` was absent.  
- The trajectory’s inventory never included `walls_with_openings` or `wall_solids`, ruling out direct use of `wall_footprints` for door resolution.
