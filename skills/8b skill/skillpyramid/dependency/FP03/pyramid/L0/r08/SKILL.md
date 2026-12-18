---
name: dependency-fp03-r08
description: |
  Skill: Wall Solid Extrusion and Opening Cuts for Complete Model
---

### Skill: Wall Solid Extrusion and Opening Cuts for Complete Model  
**Supported Rules**:  
1. **Extrude Walls Before Openings**: To generate `walls_with_openings`, wall solids (`wall_solids`) must first be created via `extrude_walls`. This is required because `cut_openings` depends on solid wall geometry.  
2. **Door Position Resolution**: `resolve_door_positions` produces `door_positions`, but this alone does not suffice for openings; it must be paired with `cut_openings` on `wall_solids`.  

**Applicability**:  
- **Required for**: Achieving the `complete_model` deliverable.  
- **Untested Possibility**: Could `cut_openings` operate on `wall_network` instead of `wall_solids`? The evidence rules this out, as `wall_network` lacks 3D solid geometry needed for cutting.  

**Unresolved Cases**:  
- **Missing Steps**: The trajectory omitted `extrude_walls` and `cut_openings`, leading to the absence of `walls_with_openings` at submission. This highlights a dependency chain not fully addressed.  
- **Alternative Explanation**: Could `assembled_plan` implicitly include openings? No, as `assembled_plan` is a 2D registration of fragments, not a 3D model.  

**Citation**: Trajectory R08’s failed publication confirms `walls_with_openings` is mandatory, while `door_positions` alone is insufficient.
