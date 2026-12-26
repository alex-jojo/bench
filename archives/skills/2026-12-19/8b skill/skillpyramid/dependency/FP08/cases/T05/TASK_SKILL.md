# Wall Openings Sequential Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Cut scheduled openings in walls using sequential processing of architectural drawings to produce `walls_with_openings`.

## Possible Strategies
1. **Wall Network Foundation**: Join split axes into a wall network using `weld_endpoints` (required for `build_wall_footprints`).  
2. **Wall Footprints**: Construct wall footprints from the wall network.  
3. **Wall Extrusion**: Generate full-height wall solids from footprints.  
4. **Door Positioning**: Resolve door positions using split axes and metric calibration.  
5. **Cut Openings**: Execute `cut_openings` with wall solids and door positions.  
6. **Final Publication**: Submit `walls_with_openings` once all prerequisites are met.  

## Retrieved Lessons
- **Dependency Chain**: `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` (from `dependency-fp08-r05`).  
- **Extrusion Requirement**: `extrude_walls` is mandatory if `wall_solids` is not in starting stock (from `dependency-fp08-r04`).  
- **Metric Calibration**: `metric_mosaic` in starting stock eliminates need for east/west sheet calibration (from `complete-model-assembly-chain`).  

## Execution Checklist
1. **Verify Inputs**: Confirm `split_axes` (from starting stock) and `metric_mosaic` (from starting stock) are available.  
2. **Join Axes**: Execute `weld_endpoints` to create `wall_network` (required for `build_wall_footprints`).  
3. **Build Footprints**: Run `build_wall_footprints` using `wall_network` to generate `wall_footprints`.  
4. **Extrude Walls**: Use `extrude_walls` on `wall_footprints` to produce `wall_solids` (critical for `cut_openings`).  
5. **Resolve Doors**: Call `resolve_door_positions` with `split_axes` and `metric_mosaic` to obtain `door_positions`.  
6. **Cut Openings**: Perform `cut_openings` using `wall_solids` and `door_positions` to finalize `walls_with_openings`.  
7. **Inspect Outputs**: Use `inspect` to confirm `walls_with_openings` and all intermediate outputs (e.g., `wall_solids`, `door_positions`) are in `available_outputs`.  
8. **Publish**: Execute `publish` only if `walls_with_openings` is present and all prerequisites are satisfied.  

## Cautions
- **Missing Steps**: Skipping `weld_endpoints` or `extrude_walls` will void the candidate.  
- **Resource Limits**: Monitor `work_units` (12 available) and `remaining_calls` (14) to avoid exceeding limits.  
- **Calibration**: `metric_mosaic` in starting stock eliminates need for east/west sheet calibration.  
- **Order Sensitivity**: `resolve_door_positions` must precede `cut_openings`; reverse order causes failure.  
- **Inventory Checks**: Always use `inspect` to verify outputs before proceeding to next steps.  

Current observations and environment feedback always override this skill.