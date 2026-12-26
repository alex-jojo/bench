# Wall Openings Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver walls with all scheduled openings cut by sequentially processing wall networks, resolving door positions, and cutting openings.

## Possible Strategies
1. **Trace Rooms**: Generate room boundaries from the wall network to define spatial relationships.
2. **Resolve Door Positions**: Use wall network and room boundaries to locate openings.
3. **Extrude Walls**: Convert wall footprints into full-height solids.
4. **Cut Openings**: Apply resolved door positions to wall solids to produce final output.

## Retrieved Lessons
- **Dependency Chain**: `trace_rooms → resolve_door_positions → extrude_walls → cut_openings` ensures all prerequisites are met (dependency-fp07-r06).
- **Wall Network Prerequisite**: `resolve_door_positions` requires both `wall_network` and `room_boundaries` (dependency-fp07-r12).
- **Extrusion Necessity**: `cut_openings` depends on `wall_solids` from `extrude_walls` (dependency-fp07-r09).

## Execution Checklist
1. **Check Room Boundaries**:  
   - If `room_boundaries` is missing, run `trace_rooms` to generate it.  
   - **Input**: `wall_network` (available in starting stock).  
   - **Output**: `room_boundaries`.  

2. **Resolve Door Positions**:  
   - Run `resolve_door_positions` using `wall_network` and `room_boundaries`.  
   - **Input**: `wall_network` (starting stock), `room_boundaries` (from step 1).  
   - **Output**: `door_positions`.  

3. **Extrude Walls**:  
   - Run `extrude_walls` to generate full-height wall solids.  
   - **Input**: `wall_network` (starting stock).  
   - **Output**: `wall_solids`.  

4. **Cut Openings**:  
   - Run `cut_openings` using `wall_solids` and `door_positions`.  
   - **Input**: `wall_solids` (from step 3), `door_positions` (from step 2).  
   - **Output**: `walls_with_openings` (required deliverable).  

5. **Submit Result**:  
   - Use `publish` only when `walls_with_openings` is confirmed in inventory.  

## Cautions
- **Missing Room Boundaries**: If `room_boundaries` are absent, `resolve_door_positions` fails. Trace rooms first.  
- **Extrusion Dependency**: Skipping `extrude_walls` prevents `cut_openings` from executing.  
- **Single-Use Rules**: Repeating steps (e.g., `resolve_door_positions`) voids the candidate.  
- **Resource Limits**: Monitor work units (12 available) and calls (14 remaining) to avoid exceeding limits.  

Current observations and environment feedback always override this skill.