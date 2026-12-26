---
name: dependency-fp02-r09
description: |
  Provisional Skill: Sequential Processing for Complete Model Assembly
---

### Provisional Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules:**  
1. **Extrude Walls First:** `extrude_walls` must precede `cut_openings` to generate `wall_solids`, which are required for scheduling openings.  
2. **Door Position Resolution:** `resolve_door_positions` depends on `wall_network` (from `weld_endpoints`) and `split_axes` to determine openings' coordinates.  
3. **Openings Integration:** `cut_openings` requires both `walls_with_openings` (from `cut_openings`) and `door_positions` to produce finalized walls.  
4. **Floor Slabs Finalization:** `build_floor_slabs` depends on `room_boundaries` (from `trace_rooms`) and `wall_solids` to complete the model.  
5. **Publication Dependency:** `publish` is only valid when `floor_slabs`, `walls_with_openings`, `room_boundaries`, and `metric_mosaic` are all present.  

**Applicability:**  
This sequence applies to work orders requiring a complete model with doors, rooms, and calibrated metrics. It assumes starting_stock includes `assembled_plan`, `metric_mosaic`, `split_axes`, `wall_axes`, `wall_footprints`, and `wall_network`.  

**Unresolved Cases:**  
- Alternative sequences (e.g., calibrating sheets before extruding walls) may exist but are untested.  
- The role of `calibrate_east_sheet`/`calibrate_west_sheet` in metric alignment is not explicitly validated here.  

**Citation:**  
Trajectory `R09` (FP02) demonstrates this workflow’s success, with all steps contributing to the `complete_model` target. The terminal `publish` action was accepted, confirming the dependency chain.  

**Note:** This skill is provisional and applies only to the observed conditions. Other workflows may require adjustments based on starting_stock or target deliverables.
