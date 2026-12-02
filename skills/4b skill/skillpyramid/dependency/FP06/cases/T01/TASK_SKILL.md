# Complete Model Construction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model by integrating floor slabs, walls, and door openings through sequential calibration, spatial definition, and validation steps.

## Possible Strategies
1. Calibrate east/west fragments to establish a common frame
2. Stitch fragments into a unified plan
3. Define wall axes and networks
4. Resolve door positions in model coordinates
5. Extrude walls and cut openings
6. Build floor slabs and validate room boundaries

## Retrieved Lessons
- Calibrate fragments first (east_west_sheet calibration)
- Stitch sheets before spatial operations
- Resolve door positions before modifying walls
- Build floors last to ensure spatial coherence
- Validate all required outputs before publishing

## Execution Checklist
1. **Calibrate Fragments**  
   - Use `calibrate_east_sheet` (produces: east_metric)  
   - Use `calibrate_west_sheet` (produces: west_metric)  

2. **Stitch Plan**  
   - Use `stitch_sheets` (produces: assembled_plan)  

3. **Define Wall Axes**  
   - Use `extract_wall_axes` (produces: wall_axes)  
   - Use `split_intersections` (produces: split_axes)  
   - Use `weld_endpoints` (produces: wall_network)  

4. **Resolve Door Positions**  
   - Use `resolve_door_positions` (produces: door_positions)  

5. **Extrude Walls**  
   - Use `extrude_walls` (produces: wall_solids)  

6. **Cut Openings**  
   - Use `cut_openings` (produces: walls_with_openings)  

7. **Build Floors**  
   - Use `build_floor_slabs` (produces: floor_slabs)  
   - Use `trace_rooms` (produces: room_boundaries)  

8. **Validate and Publish**  
   - Confirm `floor_slabs`, `walls_with_openings`, `room_boundaries`, and `assembled_plan` are in inventory  
   - Use `publish` to export the complete_model  

## Cautions
- Do not repeat completed processing steps (e.g., calibrate_east_sheet after west_sheet)  
- Ensure all inputs are available before proceeding (e.g., wall_axes before extrude_walls)  
- Prioritize calibration before spatial operations to avoid misalignment  
- Missing `floor_slabs` or `walls_with_openings` will fail publication  
- Use `inspect` to verify inventory before each step  

Current observations and environment feedback always override this skill.