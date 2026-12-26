# Cut Openings in Wall Model

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `walls_with_openings` by sequentially resolving door positions, extruding walls from footprints, and cutting openings using room boundaries and wall solids.

## Possible Strategies
1. Build wall footprints from source sheets
2. Extrude walls to create full-height solids
3. Trace rooms to establish boundary data
4. Resolve door positions using room boundaries
5. Cut openings in wall solids

## Retrieved Lessons
- **Dependency-fp03-r05**: Requires `trace_rooms → extrude_walls → resolve_door_positions → cut_openings` sequence for room-aware door placement
- **Dependency-fp03-r17**: Confirms `extrude_walls` must precede `cut_openings` and `resolve_door_positions` is mandatory
- **Dependency-fp03-r04**: Emphasizes room boundaries are critical for accurate door position resolution

## Execution Checklist
1. **Confirm Inputs**: 
   - `source_sheets` available (starting stock)
   - `west_metric` available (starting stock)
2. **Build Wall Footprints**: 
   - Execute `build_wall_footprints` to create `wall_footprints` from source sheets
   - Verify `wall_footprints` in `available_outputs`
3. **Extrude Walls**: 
   - Run `extrude_walls` to generate `wall_solids`
   - Confirm `wall_solids` appears in `available_outputs`
4. **Trace Rooms**: 
   - Execute `trace_rooms` to produce `room_boundaries`
   - Validate `room_boundaries` in `available_outputs`
5. **Resolve Door Positions**: 
   - Run `resolve_door_positions` to obtain `door_positions`
   - Confirm `door_positions` in `available_outputs`
6. **Cut Openings**: 
   - Apply `cut_openings` using `wall_solids` and `door_positions`
   - Verify `walls_with_openings` in `available_outputs`
7. **Finalize**: 
   - Use `publish` when all required outputs are confirmed

## Cautions
- Requires sequential processing; missing inputs will block `cut_openings`
- Cannot repeat `extrude_walls` or `resolve_door_positions` once executed
- Ensure `room_boundaries` are available before door position resolution
- Monitor work units (12 available) and remaining calls (14)
- Starting stock includes `west_metric` but not `east_metric` - calibrate_east_sheet may be unnecessary

Current observations and environment feedback always override this skill.