# Complete Architectural Model Assembly with Door Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate a complete architectural model including floors, walls with door openings, and calibrated drawings from source sheets. Requires sequential processing of wall geometry, door scheduling, and structural extrusion.

## Possible Strategies
1. Stitch source sheets into an assembled plan for unified calibration
2. Calibrate east and west fragments to create metric alignment
3. Extract and split wall axes for network preparation
4. Resolve door positions using wall geometry coordinates
5. Cut openings in wall solids based on resolved positions
6. Extrude wall footprints into full-height structural elements
7. Build room floor slabs for complete spatial definition
8. Verify all required outputs before final publication

## Retrieved Lessons
- **Wall Network Foundation**: Use `weld_endpoints` to form coherent wall structure before room tracing (from dependency-fp12-r10)
- **Door Integration**: Resolve door positions (`resolve_door_positions`) after wall solids are generated (from dependency-fp12-r19)
- **Extrusion Dependency**: Extrude walls (`extrude_walls`) requires valid wall footprints (`build_wall_footprints`) (from dependency-fp12-r10)
- **Calibration Workflow**: Calibrate fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) before assembling drawings (from dependency-fp12-r17)
- **Opening Workflow**: Cut openings (`cut_openings`) requires both wall solids and door positions (from dependency-fp12-r18)

## Execution Checklist
1. **Stitch Sheets**: Use `stitch_sheets` to create `assembled_plan` from source_sheets
2. **Calibrate Fragments**: Execute `calibrate_east_sheet` and `calibrate_west_sheet` for metric alignment
3. **Extract Axes**: Run `extract_wall_axes` to get `wall_axes` for network preparation
4. **Split Intersections**: Use `split_intersections` → `split_axes` to prepare axis network
5. **Weld Endpoints**: Execute `weld_endpoints` → `wall_network` for coherent wall structure
6. **Build Walls**: Run `build_wall_footprints` → `extrude_walls` → `wall_solids`
7. **Resolve Doors**: [reuse skill: resolve-door-positions | when: wall_solids available | provides: door_positions]
8. **Cut Openings**: Use `cut_openings` with `door_positions` → `walls_with_openings`
9. **Build Floors**: Execute `build_floor_slabs` for floor structure
10. **Inspect Inventory**: Use `inspect` to confirm `floor_slabs`, `walls_with_openings`, and `room_boundaries` are available
11. **Publish Model**: Use `publish` when all required outputs are in inventory

## Cautions
- Requires sequential processing; missing any intermediate output will block subsequent steps
- Cannot operate on 2D footprints - must have valid wall network or solids
- `cut_openings` requires both wall solids and door positions
- If `wall_network` is already available, skip `split_intersections` and `weld_endpoints`
- Verify `walls_with_openings` appears in `available_outputs` before final publication
- Work units are limited (12 available), prioritize critical operations first

Current observations and environment feedback always override this skill.

## Reuse Plan
[reuse skill: resolve-door-positions | when: the workflow needs resolve-door-positions | provides: Locate door positions in model coordinates based on wall geometry.]