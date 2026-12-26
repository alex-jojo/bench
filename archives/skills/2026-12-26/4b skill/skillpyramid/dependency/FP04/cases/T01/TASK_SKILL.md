# Complete Room Model with Doors

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct a complete architectural model incorporating room floors, walls, and scheduled door openings through sequential calibration, assembly, and modification steps.

## Possible Strategies
1. **Fragment Calibration**: Calibrate east and west fragments to establish a common coordinate system.
2. **Fragment Assembly**: Stitch fragments into a unified plan using the `stitch_sheets` tool.
3. **Structural Foundation**: Build floor slabs and wall solids using available outputs.
4. **Spatial Definition**: Extract wall axes, resolve door positions, and modify walls to include openings.
5. **Final Publication**: Confirm all required outputs before publishing the complete model.

## Retrieved Lessons
- **Sequential Tool Application**: Follow the order of `calibrate_east_sheet → calibrate_west_sheet → stitch_sheets → extrude_walls → trace_rooms → resolve_door_positions → cut_openings → build_floor_slabs`.
- **Fragment Integration**: Use `stitch_sheets` to combine fragments when `assembled_plan` is required.
- **Door Handling**: Resolve door positions before cutting openings in walls.

## Execution Checklist
1. **Calibrate Fragments**: 
   - `calibrate_east_sheet` (produces `east_metric`)
   - `calibrate_west_sheet` (produces `west_metric`)

2. **Assemble Fragments**: 
   - `stitch_sheets` (produces `assembled_plan`)

3. **Build Structural Components**: 
   - `extrude_walls` (produces `wall_solids`)
   - `build_floor_slabs` (produces `floor_slabs`)

4. **Define Spatial Relationships**: 
   - `extract_wall_axes` (produces `wall_axes`)
   - `trace_rooms` (produces `room_boundaries`)

5. **Process Openings**: 
   - `resolve_door_positions` (produces `door_positions`)
   - `cut_openings` (produces `walls_with_openings`)

6. **Finalize Model**: 
   - Confirm `floor_slabs`, `walls_with_openings`, `assembled_plan` are in `available_outputs`
   - Use `publish` to export the complete model

## Cautions
- Avoid repeating completed processing steps (e.g., `extrude_walls` after `wall_solids` is already present).
- Ensure `door_positions` is resolved before `cut_openings` to avoid missing openings.
- Monitor work units and remaining calls to prevent exhaustion.
- Do not skip `stitch_sheets` if `assembled_plan` is required for the deliverable.

Current observations and environment feedback always override this skill.