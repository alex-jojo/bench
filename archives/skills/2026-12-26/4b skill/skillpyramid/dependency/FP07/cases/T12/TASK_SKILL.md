# Build Floor Slabs and Door Positions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Coordinate architectural modeling workflows to generate floor slabs and door positions by resolving wall axes, room boundaries, and wall networks. The final output is a complete model containing floor slabs and walls with scheduled door openings.

## Possible Strategies
1. **Leverage Existing Infrastructure**: Use pre-resolved wall_network and room_boundaries from starting_stock to avoid redundant processing. 
2. **Sequential Processing**: Extrude walls to generate wall_solids, then cut openings for doors. Build floor slabs using room boundaries.
3. **Publish When Ready**: Confirm all required outputs (floor_slabs, walls_with_openings) are in inventory before publishing.

## Retrieved Lessons
- **Wall Network & Room Boundaries**: Use `weld_endpoints` and `trace_rooms` to ensure coherent wall and room data (already resolved in starting_stock).
- **Door Positioning**: `resolve_door_positions` is already available in starting_stock, so no need to reprocess.
- **Single-Use Processing**: Avoid reprocessing `floor_slabs` or `walls_with_openings` once produced.

## Execution Checklist
1. **Confirm Inputs**: 
   - `wall_network` (from `weld_endpoints`) is available.
   - `room_boundaries` (from `trace_rooms`) is available.
   - `door_positions` (from `resolve_door_positions`) is available in starting_stock.

2. **Extrude Walls**: 
   - Use `extrude_walls` with `wall_axes` (from `extract_wall_axes`) to generate `wall_solids`. 
   - This step is required to create `walls_with_openings`.

3. **Cut Door Openings**: 
   - Apply `cut_openings` with `door_positions` and `wall_solids` to produce `walls_with_openings`.

4. **Build Floor Slabs**: 
   - Use `build_floor_slabs` with `room_boundaries` and `wall_network` to generate `floor_slabs`.

5. **Publish**: 
   - Confirm `floor_slabs` and `walls_with_openings` are in inventory. 
   - Use `publish` to finalize the complete_model.

## Cautions
- **Work Unit Management**: Each processing step costs 1 work unit. Prioritize essential steps (extrude_walls, cut_openings, build_floor_slabs) to stay within 12 work units.
- **No Redundant Calibrations**: `east_metric` and `west_metric` are already available; avoid recalibrating.
- **Single-Use Processing**: Once `floor_slabs` or `walls_with_openings` are produced, they cannot be reprocessed.
- **Dependencies**: Ensure `wall_solids` is generated before `cut_openings`, and `room_boundaries` is available before `build_floor_slabs`.

Current observations and environment feedback always override this skill.