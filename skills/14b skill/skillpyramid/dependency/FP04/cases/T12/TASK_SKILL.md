# Complete Model Assembly Strategy  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Assemble a complete building model with room boundaries, walls containing scheduled openings, and floor slabs.  

## Possible Strategies  
Follow a structured workflow:  
1. **Verify calibration**: Confirm `assembled_plan` and `metric_mosaic` are present (already in starting_stock).  
2. **Generate wall solids**: Use `extrude_walls` on `wall_footprints` (from starting_stock) to produce `wall_solids`.  
3. **Cut openings**: Apply `cut_openings` to `wall_solids` using `door_positions` (from starting_stock) to create `walls_with_openings`.  
4. **Construct floor slabs**: Use `build_floor_slabs` with `room_boundaries` (from starting_stock) to generate `floor_slabs`.  
5. **Publish**: Confirm all required outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`) are present before calling `publish`.  

## Retrieved Lessons  
- **building-complete-model-workflow**: Sequential phases of calibration, network generation, room tracing, door positioning, and floor construction.  
- **complete-model-assembly-workflow**: High-level model assembly with rooms, walls, and slabs.  
- **dependency-fp04-r16**: `build_floor_slabs` and `cut_openings` are necessary for `complete_model`.  
- **dependency-fp04-r06**: Ensure `resolve_door_positions` is executed (already in starting_stock as `door_positions`).  

## Execution Checklist  
1. **Check wall_solids**: If missing, run `extrude_walls` using `wall_footprints` (from starting_stock).  
2. **Cut openings**: Use `cut_openings` with `wall_solids` and `door_positions` (both must be present).  
3. **Build floor slabs**: Run `build_floor_slabs` using `room_boundaries` (from starting_stock).  
4. **Verify outputs**: Confirm presence of `floor_slabs`, `walls_with_openings`, and `room_boundaries` in inventory.  
5. **Publish**: Use `publish` only when all required outputs are confirmed and remaining calls are sufficient.  

## Cautions  
- Avoid reprocessing steps like `stitch_sheets` or `trace_rooms` (already completed in starting_stock).  
- Ensure `extrude_walls` precedes `cut_openings` to generate required `wall_solids`.  
- Validate `door_positions` align with `wall_network` (from starting_stock) before final publication.  
- Do not repeat operations like `build_floor_slabs` (single-use and voids the candidate).  

Current observations and environment feedback always override this skill.