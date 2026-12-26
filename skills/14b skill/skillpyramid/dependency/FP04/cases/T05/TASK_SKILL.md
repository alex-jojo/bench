# Wall Model with Openings Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls with scheduled openings (output: walls_with_openings) by assembling structural components from a floor plan.

## Possible Strategies
1. Verify availability of wall_axes and split_axes from starting_stock
2. Generate wall_network via welding endpoints
3. Build wall_footprints from wall_network
4. Extrude walls to create 3D wall_solids
5. Trace room boundaries to inform door positioning
6. Resolve door positions in model coordinates
7. Cut openings in wall_solids to produce walls_with_openings
8. Confirm deliverable completeness before final submission

## Retrieved Lessons
- **floor-plan-model-assembly-schema**: Structural assembly requires welding endpoints before extruding walls
- **dependency-fp04-r02**: Cut openings must occur after resolving door positions and extruding walls
- **dependency-fp04-r10**: Wall_solids requires sequential processing of build_wall_footprints → extrude_walls
- **dependency-fp04-r14**: Door positioning requires room boundaries from trace_rooms

## Execution Checklist
1. **Verify Inputs**  
   - Confirm availability of `wall_axes` and `split_axes` in starting_stock  
   - Use `inspect` to verify remaining work_units (minimum 3 required for welding + extruding + cutting)

2. **Generate Wall Network**  
   - Execute `weld_endpoints` to join wall segments and produce `wall_network`  
   - *Input required: wall_axes, split_axes*  
   - *Output: wall_network*

3. **Build Wall Footprints**  
   - Execute `build_wall_footprints` using `wall_network`  
   - *Input required: wall_network*  
   - *Output: wall_footprints*

4. **Extrude Walls to 3D Solids**  
   - Execute `extrude_walls` to generate `wall_solids`  
   - *Input required: wall_footprints*  
   - *Output: wall_solids*

5. **Trace Room Boundaries**  
   - Execute `trace_rooms` to identify room enclosures  
   - *Input required: assembled_plan*  
   - *Output: room_boundaries*

6. **Resolve Door Positions**  
   - Execute `resolve_door_positions` using `wall_solids` and `room_boundaries`  
   - *Input required: wall_solids, room_boundaries*  
   - *Output: door_positions*

7. **Cut Scheduled Openings**  
   - Execute `cut_openings` to produce `walls_with_openings`  
   - *Input required: wall_solids, door_positions*  
   - *Output: walls_with_openings*

8. **Final Validation**  
   - Use `inspect` to confirm `walls_with_openings` is in confirmed inventory  
   - Ensure all intermediate outputs (wall_network, wall_solids, door_positions) are present  
   - Execute `publish` only when all required outputs are confirmed

## Cautions
- Never reuse completed operations (e.g., re-running `weld_endpoints` after it's already produced `wall_network`)
- `cut_openings` must be the final operation before submission
- Avoid redundant steps like `build_floor_slabs` unless explicitly required by deliverable
- If `walls_with_openings` is missing from inventory, check if `cut_openings` was executed with valid inputs
- Work units are limited (12 available) - prioritize essential operations (welding, extruding, cutting)

Current observations and environment feedback always override this skill.