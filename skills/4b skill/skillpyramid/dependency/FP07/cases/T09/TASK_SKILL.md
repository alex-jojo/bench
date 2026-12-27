# Floor-Plan Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Coordinate architectural model assembly using calibrated fragments, wall/room relationships, and scheduled door openings to deliver a complete model.

## Possible Strategies
1. Calibrate fragments (east/west) and stitch into a unified plan
2. Extract wall axes, resolve door positions, and build structural components
3. Use existing outputs where available to minimize redundant processing
4. Validate all required artifacts before publication

## Retrieved Lessons
- **resolve-door-positions**: Locate openings in model coordinates using wall axes and room boundaries
- **floor-plan-model-orchestration**: Sequence assembly, calibration, and validation steps
- **floor-plan-model-construction**: Manage resource allocation and output verification

## Execution Checklist
1. **Calibrate fragments**  
   - Use `calibrate_west_sheet` if west fragment is uncalibrated (east is already calibrated via `east_metric`)

2. **Stitch fragments**  
   - Run `stitch_sheets` to create `assembled_plan` from source sheets

3. **Extract wall axes**  
   - Execute `extract_wall_axes` to identify wall network structure

4. **Process wall intersections**  
   - Run `split_intersections` to split axes at crossings  
   - Use `weld_endpoints` to join coincident endpoints into continuous walls

5. **Define room boundaries**  
   - Trace walls to generate `room_boundaries` via `trace_rooms`

6. **Resolve door positions**  
   - Apply `resolve_door_positions` to map scheduled openings to model coordinates

7. **Build structural components**  
   - Use `build_wall_footprints` and `extrude_walls` to generate `wall_solids`  
   - Run `cut_openings` to create `walls_with_openings`  
   - Execute `build_floor_slabs` to generate `floor_slabs`

8. **Validate and publish**  
   - Confirm all required outputs (`floor_slabs`, `walls_with_openings`, `assembled_plan`, `door_positions`) are in confirmed inventory  
   - Use `publish` to deliver `complete_model`

## Cautions
- Avoid repeating completed operations (e.g., re-calibrating already calibrated fragments)  
- Track work units and ensure sufficient resources for all steps  
- Verify door positions are resolved before wall construction  
- If `publish` fails, check for missing calibration (e.g., `calibrate_mosaic`) or unprocessed walls  
- Use `inspect` to verify inventory before final submission