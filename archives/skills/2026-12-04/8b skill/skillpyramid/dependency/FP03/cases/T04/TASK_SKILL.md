# Complete Wall Openings with Door Cutouts

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls_with_openings by resolving door positions, extruding walls, and cutting openings using existing wall network and calibration data.

## Possible Strategies
1. Trace rooms from wall_network to establish room_boundaries
2. Build wall footprints and extrude to create wall_solids
3. Resolve door positions using wall_solids and calibrated sheets
4. Cut openings in walls with resolved door positions
5. Publish final walls_with_openings

## Retrieved Lessons
- **Dependency-fp03-r04**: Requires door_positions and wall_solids with room boundaries
- **Dependency-fp03-r15**: Door positions need wall data integration and room boundaries
- **Dependency-fp03-r17**: Cut openings requires wall_solids and door_positions
- **Dependency-fp03-r05**: Trace rooms → extrude walls → resolve door positions → cut openings sequence

## Execution Checklist
1. **Trace Rooms**: 
   - Check if `wall_network` is available (confirmed in starting_stock)
   - Execute `trace_rooms` to produce `room_boundaries`
   - Verify `room_boundaries` appears in available_outputs

2. **Build Wall Footprints**: 
   - Execute `build_wall_footprints` to generate `wall_footprints`
   - Confirm `wall_footprints` is in available_outputs

3. **Extrude Walls**: 
   - Run `extrude_walls` using `wall_footprints` to create `wall_solids`
   - Validate `wall_solids` appears in available_outputs

4. **Resolve Door Positions**: 
   - Use `resolve_door_positions` with `wall_solids` and calibrated sheets (`east_metric`, `west_metric`)
   - Confirm `door_positions` is listed in available_outputs

5. **Cut Openings**: 
   - Apply `cut_openings` to `wall_solids` using `door_positions`
   - Verify `walls_with_openings` appears in available_outputs

6. **Publish**: 
   - Use `publish` only when `walls_with_openings` is confirmed in available_outputs
   - Ensure all required outputs are present before submission

## Cautions
- Requires `room_boundaries` derived from `trace_rooms` (not directly in starting_stock)
- Must build `wall_footprints` before extruding walls
- Cannot repeat `cut_openings` once executed
- Calibration sheets (`east_metric`, `west_metric`) are required for door position resolution
- Submission fails if any required output is missing

Current observations and environment feedback always override this skill.