# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Extract door positions in model coordinates by sequentially processing architectural drawings to establish wall networks and room boundaries.

## Possible Strategies
1. Assemble fragmented drawings into a unified plan
2. Extract and process wall axes
3. Create wall network and room boundaries
4. Resolve door positions using wall network

## Retrieved Lessons
- **Wall Network Foundation**: `weld_endpoints` must precede wall-related operations to ensure a unified wall network (dependency-fp08-r13)
- **Room Boundaries**: `trace_rooms` depends on wall solids to identify enclosed spaces (dependency-fp08-r13)
- **Door Position Dependency**: `resolve_door_positions` requires wall network and room boundaries (dependency-fp08-r01)
- **Sequential Execution**: Wall extrusion must occur before door positioning (dependency-fp08-r07)

## Execution Checklist
1. **Assemble Plan**  
   - Use `stitch_sheets` to register fragments in common frame (if source_sheets available)  
   - Verify `assembled_plan` in available_outputs  

2. **Extract Wall Axes**  
   - Execute `extract_wall_axes` to identify wall lines  
   - Confirm `wall_axes` in available_outputs  

3. **Process Wall Network**  
   - Run `split_intersections` to split axes at crossings  
   - Apply `weld_endpoints` to join coincident endpoints  
   - Verify `wall_network` in available_outputs  

4. **Build Wall Footprints**  
   - Use `build_wall_footprints` to create 2D wall representations  
   - Confirm `wall_footprints` in available_outputs  

5. **Extrude Walls**  
   - Execute `extrude_walls` to generate full-height wall solids  
   - Verify `wall_solids` in available_outputs  

6. **Trace Rooms**  
   - Run `trace_rooms` to identify enclosed rooms and boundaries  
   - Confirm `room_boundaries` in available_outputs  

7. **Resolve Door Positions**  
   - Execute `resolve_door_positions` to locate openings in model coordinates  
   - Verify `door_positions` in available_outputs  

8. **Final Publication**  
   - Use `publish` when all required outputs (`door_positions`) are confirmed  
   - Ensure remaining_calls > 0 before submission  

## Cautions
- Requires proper sheet calibration if fragments are misaligned  
- Wall network must be fully formed before room tracing  
- Work units must suffice for all operations (initial work_units = 12)  
- Cannot parallelize critical dependencies like wall extrusion and door resolution  
- If any prerequisite step fails, the entire workflow must restart from the first missing operation  

Current observations and environment feedback always override this skill.