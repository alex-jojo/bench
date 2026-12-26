---
name: dependency-fp08-r10
description: |
  Skill: Sequential Processing for Floor-Plan Completion
---

### Skill: Sequential Processing for Floor-Plan Completion  
**Supported Rules**:  
1. **Room Boundaries First**: `trace_rooms` must precede `build_floor_slabs` to define floor slab boundaries.  
2. **Door Positioning Before Openings**: `resolve_door_positions` must occur before `cut_openings` to locate openings accurately.  
3. **Wall Solids Availability**: If `wall_solids` is in starting_stock, skip `extrude_walls` (as in this case).  
4. **Final Publication**: `publish` requires all outputs (`floor_slabs`, `walls_with_openings`, `assembled_plan`, etc.) to be present.  

**Applicability**:  
Valid for instances where `wall_solids` is already in starting_stock, ensuring `cut_openings` can proceed without `extrude_walls`.  

**Unresolved Cases**:  
- If `wall_solids` is absent, `extrude_walls` may be required (not tested here).  
- Calibration tools (`calibrate_east_sheet`, `calibrate_west_sheet`) were unused; their necessity depends on missing `assembled_plan` or `metric_mosaic`.  

**Citations**:  
- Trajectory `R10` confirms success with `wall_solids` in starting_stock.  
- Steps 1–5 demonstrate the required sequence without extruding walls.  

**Alternative Explanations**:  
- The absence of `calibrate_mosaic` suggests the `metric_mosaic` in starting_stock was sufficient for alignment.  
- `split_intersections` or `extract_wall_axes` were not used, implying their outputs were redundant or already satisfied by prior steps.
