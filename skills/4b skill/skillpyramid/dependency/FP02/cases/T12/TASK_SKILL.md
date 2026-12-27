# Complete Floor-Wall Model

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Complete the architectural model by integrating floor slabs, walls with door openings, and calibrated fragments, leveraging pre-existing outputs to minimize redundant processing.

## Possible Strategies
1. **Leverage pre-calibrated outputs**: Use `metric_mosaic` and `assembled_plan` as the base for alignment.  
2. **Sequential wall and floor construction**: Build walls and floors in order, ensuring door openings are integrated.  
3. **Reuse existing wall network**: Use `wall_network` and `split_axes` to avoid recalibrating intersections.  
4. **Finalize with publication**: Confirm all required artifacts are present before exporting the `complete_model`.

## Retrieved Lessons
- **Sequential workflow**: Calibrate the mosaic, extract axes, weld endpoints, build footprints, extrude walls, resolve door positions, cut openings, trace rooms, and build slabs.  
- **Pre-calibrated mosaic**: `metric_mosaic` from starting stock eliminates the need for individual sheet calibration.  
- **Door integration**: `door_positions` from starting stock ensures openings are aligned with walls.  
- **Avoid redundant steps**: Skip calibration or splitting if pre-existing outputs (e.g., `split_axes`, `wall_network`) are available.

## Execution Checklist
1. **Confirm inventory**: Check for `wall_network`, `split_axes`, `wall_axes`, and `metric_mosaic` (already present).  
2. **Build wall footprints**: Use `build_wall_footprints` if `wall_footprints` is missing.  
3. **Extrude walls**: Run `extrude_walls` to generate `wall_solids` (requires `wall_footprints`).  
4. **Resolve door positions**: Apply `resolve_door_positions` to map openings to walls (if `door_positions` is missing).  
5. **Cut openings**: Use `cut_openings` to create `walls_with_openings` (requires `wall_solids` and `door_positions`).  
6. **Trace rooms**: Execute `trace_rooms` to define `room_boundaries` (if not already present).  
7. **Build floor slabs**: Run `build_floor_slabs` to finalize `floor_slabs` (requires `room_boundaries`).  
8. **Publish**: Use `publish` only when `floor_slabs`, `walls_with_openings`, `room_boundaries`, and `door_positions` are confirmed in the inventory.

## Cautions
- **No redundant calibration**: Skip `calibrate_east_sheet`, `calibrate_west_sheet`, or `calibrate_mosaic` if `metric_mosaic` is already in the inventory.  
- **Wall network alignment**: Ensure `wall_network` is correctly integrated before extruding walls.  
- **Door position validation**: Confirm `door_positions` are resolved before cutting openings.  
- **Single-use processing**: Do not repeat steps like `split_intersections` or `weld_endpoints` if their outputs are already in the inventory.  
- **Publication trigger**: Publish only after all required artifacts are confirmed in the inventory.  

Current observations and environment feedback always override this skill.