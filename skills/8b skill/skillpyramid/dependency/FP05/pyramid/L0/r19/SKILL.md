---
name: dependency-fp05-r19
description: |
  Skill: Completing a Floor-Plan Model Requires Extruding Walls and Building Floors
---

### Skill: Completing a Floor-Plan Model Requires Extruding Walls and Building Floors  
**Supported Rules**:  
1. **Wall Solids are Mandatory**: The `extrude_walls` tool must be used to generate `wall_solids` before cutting openings (`cut_openings`) or resolving door positions (`resolve_door_positions`). The absence of `wall_solids` in the final inventory (trajectory R19) directly rules out the possibility of completing the model.  
2. **Floor Slabs are Required**: The `build_floor_slabs` tool must be executed to produce `floor_slabs`, as the target deliverable explicitly includes "room floors." Trajectory R19 omitted this step, leaving `floor_slabs` unproduced.  
3. **Door Openings Depend on Wall Solids**: `cut_openings` requires `wall_solids` as input (observed in step 6 of R19, where `walls_with_openings` was not generated). The missing `wall_solids` invalidates the possibility of resolving door positions.  

**Unresolved Cases**:  
- **Alternative Path**: Could `resolve_door_positions` be applied to `wall_axes` instead of `wall_solids`? The evidence rules this out, as `cut_openings` explicitly depends on wall solids (step 6 of R19 shows `walls_with_openings` was never produced).  
- **Order of Operations**: The trajectory assumed `weld_endpoints` and `split_intersections` were sufficient for wall networks, but the absence of `wall_solids` suggests that wall extrusion must precede these steps.  

**Citations**:  
- Trajectory R19’s failed publication confirms that `floor_slabs` and `wall_solids` were missing (step 6 observation).  
- The absence of `walls_with_openings` and `door_positions` in the final inventory (step 6) rules out door-related processing as a viable alternative.  

**Applicability**: This skill applies to instances where the starting stock includes fragmented sheets (e.g., `source_sheets`, `west_metric`) but lacks wall solids or floor slabs. It does not apply to cases where walls are already extruded or floors are pre-built.
