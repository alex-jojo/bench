# Cut Openings in Wall Model

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Complete a floor-plan model by cutting scheduled openings in walls using resolved door positions and extruded wall solids.

## Possible Strategies
1. **Resolve Door Positions**: Use room boundaries to locate door openings in model coordinates.
2. **Extrude Walls**: Generate full-height wall solids from wall footprints.
3. **Cut Openings**: Apply resolved door positions to create walls_with_openings.

## Retrieved Lessons
- **Dependency Chain**: `cut_openings` requires `door_positions` and `wall_solids` (dependency-fp03-r17).  
- **Room Boundaries**: `resolve_door_positions` depends on `room_boundaries` derived from `trace_rooms` (dependency-fp03-r15).  
- **Wall Development**: `extrude_walls` must precede `cut_openings` to create valid wall geometry (dependency-fp03-r05).  

## Execution Checklist
1. **Check Room Boundaries**:  
   - Use `inspect` to verify `room_boundaries` exists in `available_outputs`.  
   - If missing, run `trace_rooms` (requires `wall_network` from `split_intersections` and `weld_endpoints`).  

2. **Extrude Walls**:  
   - Execute `extrude_walls` to produce `wall_solids` from `wall_footprints` (assumed available from starting stock).  

3. **Resolve Door Positions**:  
   - Run `resolve_door_positions` using `wall_solids` and `room_boundaries` to generate `door_positions`.  

4. **Cut Openings**:  
   - Apply `cut_openings` with `door_positions` and `wall_solids` to finalize `walls_with_openings`.  

5. **Verify Completion**:  
   - Confirm `walls_with_openings` is listed in `available_outputs` via `inspect`.  
   - Use `publish` to submit the deliverable once all prerequisites are met.  

## Cautions
- **Prerequisite Checks**: Ensure `room_boundaries`, `wall_solids`, and `door_positions` exist before executing `cut_openings`.  
- **Single-Use Operations**: Repeating steps like `trace_rooms` or `extrude_walls` voids the workflow.  
- **Resource Limits**: Monitor `work_units` and `remaining_calls` to avoid exceeding constraints.  

Current observations and environment feedback always override this skill.