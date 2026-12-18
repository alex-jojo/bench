---
name: dependency-fp09-r07
description: |
  Skill: Resolving Door Positions Requires Wall Solids or Openings Data
---

### Skill: Resolving Door Positions Requires Wall Solids or Openings Data  
**Supported Rules**:  
1. **Dependency Rule**: `resolve_door_positions` requires prior processing to generate `walls_with_openings` (via `cut_openings` after `extrude_walls`) or equivalent wall data.  
   - **Observation**: In trajectory R07, `resolve_door_positions` was never executed, and `walls_with_openings`/`wall_solids` were absent from the inventory at publish time. The rejection of `publish` confirms the missing `door_positions` artifact.  
   - **Applicability**: This rule applies when the target output is `door_positions` and the inventory lacks `walls_with_openings` or `wall_solids`.  

2. **Ordering Rule**: `resolve_door_positions` must precede `publish` if `door_positions` is the required output.  
   - **Observation**: The trajectory failed to call `resolve_door_positions`, leaving `door_positions` ungenerated.  

**Unresolved Cases**:  
- **Alternative Path**: Could `door_positions` be derived without `walls_with_openings` (e.g., via `wall_network` or `room_boundaries`)? The evidence does not rule this out, as `wall_network` and `room_boundaries` were not analyzed in this trajectory.  
- **Tool Availability**: If `extrude_walls` or `cut_openings` were skipped (e.g., due to resource constraints), could `resolve_door_positions` still succeed? The instance rules do not address this scenario.  

**Citations**:  
- Trajectory R07: `publish` failed due to absence of `door_positions` (step 5).  
- Starting stock lacked `wall_solids`/`walls_with_openings`, and `resolve_door_positions` was never invoked.  

**Note**: This skill does not establish an "always" rule. For example, if `door_positions` were generated via a different method (e.g., direct measurement), the dependency chain might differ.
