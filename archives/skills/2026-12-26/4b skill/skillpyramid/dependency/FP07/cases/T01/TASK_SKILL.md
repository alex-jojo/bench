# Build Floor Slabs and Door Positions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Floor Plan Assembly with Door Integration: Generate complete model outputs (floor_slabs, walls_with_openings, assembled_plan) by resolving wall networks, room boundaries, and door openings.

## Possible Strategies
1. Trace room boundaries from wall axes
2. Weld wall endpoints into coherent network
3. Resolve door positions using split axes and wall network
4. Extrude walls to create full-height solids
5. Cut door openings in wall solids
6. Build floor slabs using room boundaries
7. Calibrate fragments and stitch sheets for final assembly

## Retrieved Lessons
- **trace_rooms**: Extract room boundaries from wall network
- **weld_endpoints**: Join wall axes into continuous network
- **resolve_door_positions**: Locate door openings in model coordinates
- **extrude_walls**: Generate full-height wall solids
- **cut_openings**: Create door openings in wall solids
- **build_floor_slabs**: Construct floor slabs using room boundaries
- **stitch_sheets**: Register fragments in common frame
- **calibrate_mosaic**: Finalize assembled drawing calibration

## Execution Checklist
1. **Weld Wall Endpoints**  
   - Use `weld_endpoints` with `wall_axes` to create wall_network  
   - Requires: wall_axes (from extract_wall_axes)

2. **Trace Rooms**  
   - Apply `trace_rooms` to wall_network for room_boundaries  
   - Requires: wall_network (from weld_endpoints)

3. **Resolve Door Positions**  
   - Call `resolve_door_positions` with split_axes and wall_network  
   - Requires: split_axes (from split_intersections), wall_network

4. **Extrude Walls**  
   - Execute `extrude_walls` using wall_axes  
   - Produces: wall_solids

5. **Cut Openings**  
   - Use `cut_openings` with door_positions and wall_solids  
   - Requires: door_positions (from resolve_door_positions), wall_solids

6. **Build Floor Slabs**  
   - Run `build_floor_slabs` with room_boundaries and wall_network  
   - Requires: room_boundaries (from trace_rooms), wall_network

7. **Stitch Sheets**  
   - Call `stitch_sheets` to assemble east/west fragments  
   - Produces: assembled_plan

8. **Calibrate Mosaic**  
   - Use `calibrate_mosaic` to finalize assembled_plan  
   - Requires: assembled_plan (from stitch_sheets)

9. **Publish**  
   - Trigger `publish` only when floor_slabs, walls_with_openings, and assembled_plan are confirmed

## Cautions
- **Dependencies**: All prior steps (wall_network, room_boundaries) must complete successfully
- **Single-use processing**: Once floor_slabs or walls_with_openings are produced, they cannot be reprocessed
- **Resource management**: Monitor work_units (start with 12) and remaining_calls (start with 14)
- **Order sensitivity**: Skipping trace_rooms or weld_endpoints invalidates the workflow
- **Calibration**: Ensure stitch_sheets and calibrate_mosaic are executed after all fragments are processed

Current observations and environment feedback always override this skill.