---
name: dependency-fp08-r16
description: |
  Provisional Skill: Sequential Processing for Complete Model Assembly
---

### Provisional Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules**:  
1. **Extrude Walls First**: `extrude_walls` must precede `cut_openings` to generate `wall_solids`, which are required for openings.  
2. **Room Boundaries Before Floors**: `trace_rooms` (producing `room_boundaries`) must occur before `build_floor_slabs` to define floor slab extents.  
3. **Door Positions Dependency**: `resolve_door_positions` must precede `cut_openings` to provide coordinates for openings.  
4. **Final Publication**: `publish` requires all artifacts (`assembled_plan`, `floor_slabs`, `walls_with_openings`, etc.) to be present.  

**Observations**:  
- Trajectory **R16** successfully completes the task by following this sequence, with no irreversible failures.  
- `cut_openings` depends on `resolve_door_positions` and `wall_solids` (from `extrude_walls`), confirming dependencies.  
- `build_floor_slabs` is applied after `trace_rooms`, aligning with room-boundary-defined floor areas.  

**Unresolved Cases**:  
- **Alternative Order**: Could `stitch_sheets` or `calibrate_mosaic` be inserted earlier? The evidence does not rule this out, as starting_stock includes `assembled_plan` and `metric_mosaic` pre-emptively.  
- **Parallel Processing**: Might `calibrate_east_sheet`/`calibrate_west_sheet` be executed in parallel? The trajectory does not test this, so it remains untested.  

**Applicability**: Valid for instances with starting_stock including `assembled_plan`, `metric_mosaic`, `split_axes`, `wall_axes`, `wall_footprints`, and `wall_network`. Not universally applicable without further testing.
