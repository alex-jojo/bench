---
name: dependency-fp08-r09
description: |
  Skill: Wall Extrusion and Opening Cuts are Sequential Dependencies
---

### Skill: Wall Extrusion and Opening Cuts are Sequential Dependencies  
**Supported Rules**:  
1. **Extrude Walls Before Cutting Openings**: To produce `walls_with_openings`, the intermediate output `wall_solids` (from `extrude_walls`) must exist. The trajectory omitted `extrude_walls`, leaving `wall_solids` ungenerated, which invalidated the subsequent `cut_openings` step (though `resolve_door_positions` was executed).  
2. **Wall Footprints Are Not Sufficient**: The `build_wall_footprints` step alone does not produce `wall_solids`, which are required for `cut_openings`. The trajectory’s reliance on `wall_footprints` and `trace_rooms` was insufficient for the deliverable.  

**Unresolved Cases**:  
- **Alternative Path**: Could `wall_network` (from `weld_endpoints`) or `split_axes` (from `split_intersections`) have indirectly enabled `wall_solids`? The evidence does not confirm this; `extrude_walls` remains the explicit prerequisite.  
- **Tool Order Flexibility**: The trajectory’s order (e.g., `build_wall_footprints` before `extrude_walls`) may not be the only valid sequence, but the missing `extrude_walls` step definitively rules out completing the deliverable.  

**Observations**:  
- Trajectory R09’s publication rejection confirms `walls_with_openings` was missing, tied to the absence of `wall_solids`.  
- `resolve_door_positions` was executed, but without `cut_openings`, door openings could not be applied to walls.  

**Applicability**: This rule applies to instances requiring walls with openings, where `extrude_walls` must precede `cut_openings`.
