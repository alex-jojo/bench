# Complete Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct a complete architectural model with floors, walls, and scheduled door openings by resolving dependencies between structural elements, room boundaries, and door placements.

## Possible Strategies
1. **Foundation Setup**: 
   - Calibrate east and west fragments (`calibrate_east_sheet`, `calibrate_west_sheet`)
   - Stitch sheets into an assembled plan (`stitch_sheets`)
2. **Wall Structure**: 
   - Extract wall axes (`extract_wall_axes`) → split intersections (`split_intersections`) → weld endpoints (`weld_endpoints`)
   - Trace rooms to define boundaries (`trace_rooms`)
3. **Floor Construction**: 
   - Build floor slabs using room boundaries (`build_floor_slabs`)
4. **Wall Development**: 
   - Extrude walls into full-height solids (`extrude_walls`)
   - Resolve door positions using wall network (`resolve_door_positions`)
5. **Final Assembly**: 
   - Cut openings in wall solids with door coordinates (`cut_openings`)
   - Publish only after confirming all structural elements are present

## Retrieved Lessons
- **Floor Slabs Precedence**: `build_floor_slabs` must occur before `publish` (dependency-fp11-r02)
- **Sequential Processing**: Wall footprints → wall solids → openings (dependency-fp11-r10)
- **Door Position Dependency**: Requires wall network and room boundaries (dependency-fp11-r03)
- **Construction Before Publication**: All structural elements (floors, walls, openings) must be explicitly generated (dependency-fp11-r19)

## Execution Checklist
1. **Calibrate Fragments**: 
   - Use `calibrate_east_sheet` and `calibrate_west_sheet` 
   - Verify `east_metric` and `west_metric` in inventory
2. **Assemble Plan**: 
   - Execute `stitch_sheets` to create `assembled_plan`
3. **Process Walls**: 
   - Run `extract_wall_axes` → `split_intersections` → `weld_endpoints` 
   - Confirm `wall_network` is available
4. **Trace Rooms**: 
   - Use `trace_rooms` to generate `room_boundaries`
5. **Build Floors**: 
   - Execute `build_floor_slabs` using `room_boundaries`
6. **Extrude Walls**: 
   - Run `extrude_walls` to create `wall_solids`
7. **Resolve Doors**: 
   - Use `resolve_door_positions` with `wall_network` 
   - Confirm `door_positions` is available
8. **Cut Openings**: 
   - Execute `cut_openings` to produce `walls_with_openings`
9. **Final Verification**: 
   - Inspect inventory for: `floor_slabs`, `walls_with_openings`, `assembled_plan`, `door_positions`
   - Ensure work_units ≥ 0 before `publish`
10. **Publish Model**: 
    - Use `publish` only when all required outputs are confirmed

## Cautions
- Do not repeat calibrations or wall processing steps
- Verify `floor_slabs` and `walls_with_openings` are explicitly generated
- Monitor work_units throughout the sequence (initial allocation: 12)
- If any step fails, restart from the last confirmed inventory state
- Avoid omitting wall network or room boundary processing for door position resolution