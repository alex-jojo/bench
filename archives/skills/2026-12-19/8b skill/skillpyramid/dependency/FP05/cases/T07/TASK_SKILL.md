# Wall Openings Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls_with_openings by sequentially resolving door positions, extruding walls from footprints, and cutting openings using calibrated metrics.

## Possible Strategies
1. **Stitch Sheets**: Combine source_sheets into an assembled_plan using `stitch_sheets`  
2. **Extract Wall Axes**: Derive wall_axes from the assembled_plan via `extract_wall_axes`  
3. **Split Intersections**: Refine axes into split_axes using `split_intersections`  
4. **Weld Endpoints**: Form wall_network from split_axes via `weld_endpoints`  
5. **Build Wall Footprints**: Create wall_footprints from wall_network via `build_wall_footprints`  
6. **Extrude Walls**: Generate wall_solids from wall_footprints via `extrude_walls`  
7. **Resolve Door Positions**: Locate openings in wall_network via `resolve_door_positions`  
8. **Cut Openings**: Finalize walls_with_openings using resolved door positions via `cut_openings`  
9. **Verify Inventory**: Confirm all required outputs are available before submission  

## Retrieved Lessons
- **Dependency Chain**: `extrude_walls` must precede `cut_openings` (wall_solids → walls_with_openings)  
- **Door Resolution**: `resolve_door_positions` requires wall_network as input  
- **Sequential Processing**: Wall network formation (split_intersections → weld_endpoints) is foundational  

## Execution Checklist
- **Confirm Inputs**: Ensure `source_sheets` and `west_metric` are in inventory  
- **Stitch Sheets**: Execute `stitch_sheets` to create `assembled_plan`  
- **Extract Axes**: Run `extract_wall_axes` on `assembled_plan`  
- **Split Axes**: Use `split_intersections` on `wall_axes`  
- **Weld Network**: Apply `weld_endpoints` to `split_axes`  
- **Build Footprints**: Execute `build_wall_footprints` on `wall_network`  
- **Extrude Walls**: Run `extrude_walls` on `wall_footprints`  
- **Resolve Doors**: Use `resolve_door_positions` on `wall_network`  
- **Cut Openings**: Finalize with `cut_openings` using `door_positions`  
- **Inspect Inventory**: Verify `walls_with_openings` is available  
- **Publish Output**: Use `publish` to deliver `walls_with_openings`  

## Cautions
- **Resource Limits**: 12 work units available for processing  
- **Single-Use Constraints**: Repeating steps voids the workflow  
- **Prerequisite Order**: Wall network must form before door resolution  
- **Inventory Checks**: Ensure all intermediate outputs (wall_solids, door_positions) are present before final step  
- **Calibration Note**: West_metric is available but east_metric may be required for full alignment  

Current observations and environment feedback always override this skill.