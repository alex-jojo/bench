# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve scheduled door positions in model coordinates by sequentially processing calibrated drawing fragments and spatial elements.

## Possible Strategies
1. Stitch east and west fragments to create a unified plan.
2. Extract and refine wall axes for accurate positioning.
3. Build wall networks and trace room boundaries.
4. Extrude walls and cut openings for precise door placement.
5. Resolve door positions using model coordinates.

## Retrieved Lessons
- **build-floor-slabs-sequence**: For sequential processing of architectural elements, ensuring spatial consistency across steps.
- **calibrate_mosaic**: For aligning fragments in a common frame before detailed processing.

## Execution Checklist
1. **Stitch Sheets**: Use `stitch_sheets` with east_metric and west_metric to create assembled_plan.  
2. **Extract Wall Axes**: Run `extract_wall_axes` on assembled_plan to get wall_axes.  
3. **Split Intersections**: Apply `split_intersections` to refine wall_axes into split_axes.  
4. **Weld Endpoints**: Use `weld_endpoints` to join split_axes into wall_network.  
5. **Build Wall Footprints**: Generate wall_footprints from wall_network and wall_axes.  
6. **Trace Rooms**: Run `trace_rooms` to define room_boundaries.  
7. **Extrude Walls**: Use `extrude_walls` to create wall_solids from room_boundaries.  
8. **Cut Openings**: Apply `cut_openings` to wall_solids to produce walls_with_openings.  
9. **Resolve Door Positions**: Execute `resolve_door_positions` to locate door positions in model coordinates.  
10. **Publish**: Confirm door_positions is in confirmed inventory and call `publish`.

## Cautions
- Ensure `stitch_sheets` is executed first to align east and west fragments.  
- Avoid re-running completed tools (single-use processing).  
- Verify all prerequisites (e.g., wall_network, room_boundaries) are available before advancing.  
- Monitor work_units and remaining_calls to avoid exceeding resource limits.  
- If `resolve_door_positions` fails, recheck wall_solids and openings for alignment issues.  

Current observations and environment feedback always override this skill.