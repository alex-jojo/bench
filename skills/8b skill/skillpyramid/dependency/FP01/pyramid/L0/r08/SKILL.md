---
name: dependency-fp01-r08
description: |
  Skill: Wall Extrusion and Opening Cuts are Required for Complete Model
---

### Skill: Wall Extrusion and Opening Cuts are Required for Complete Model  
**Supported Rules**:  
1. **Extrude Walls Before Door Resolution**: To generate `walls_with_openings`, `extrude_walls` (producing `wall_solids`) must precede `cut_openings` and `resolve_door_positions`. The trajectory omitted `extrude_walls`, leaving `wall_solids` missing, which invalidated `walls_with_openings` and `door_positions` (as observed in the rejected publication).  
2. **Sequential Dependency**: `stitch_sheets` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `extrude_walls` → `cut_openings` → `resolve_door_positions` → `trace_rooms` → `build_floor_slabs` → `publish` is the required order. Deviating from this (e.g., skipping `extrude_walls`) breaks the chain.  

**Unresolved Cases**:  
- **Alternative Path**: Could `resolve_door_positions` or `trace_rooms` be executed without `walls_with_openings`? The evidence rules this out, as `door_positions` depends on `walls_with_openings` (missing in the trajectory).  
- **Tool Reuse**: Could `wall_solids` be reused from a prior instance? No, as the problem states "each processing operation that produced a listed output has already run and cannot be repeated."  

**Observations**:  
- Trajectory R08 failed at `publish` due to missing `walls_with_openings` (required for `door_positions` and `complete_model`).  
- `extrude_walls` and `cut_openings` were omitted, violating the dependency chain.  

**Applicability**: This rule applies to all instances requiring wall solids with openings. Untested cases include scenarios where wall footprints (`wall_footprints`) are pre-existing, but the evidence here rules out skipping extrusion.
