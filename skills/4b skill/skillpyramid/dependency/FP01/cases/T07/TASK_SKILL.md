# Wall Modification Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute a coordinated workflow to generate walls_with_openings by calibrating fragments, assembling them, extracting wall axes, extruding walls, resolving openings, and cutting them.

## Possible Strategies
1. **Calibrate fragments**: Use `calibrate_east_sheet` and `calibrate_west_sheet` to align the east and west fragments.
2. **Assemble fragments**: Stitch the calibrated sheets into a unified plan using `stitch_sheets`.
3. **Extract axes**: Use `extract_wall_axes` to define wall alignment across the plan.
4. **Generate walls**: Extrude walls into full-height solids with `extrude_walls`.
5. **Resolve openings**: Locate scheduled openings with `resolve_door_positions`.
6. **Cut openings**: Apply `cut_openings` to create walls_with_openings.

## Retrieved Lessons
- **dependency-fp01-r18**: Delegates wall modification to a canonical workflow, ensuring openings are resolved before cutting.
- **dependency-fp01-r12**: Requires sequential processing of wall axes, networks, and room boundaries to generate floor slabs.
- **dependency-fp01-r15**: Confirms `build_floor_slabs` is critical for valid wall assembly, though not directly required here.

## Execution Checklist
1. **Calibrate east fragment**: Call `calibrate_east_sheet` to produce `east_metric` (required for stitching).
2. **Stitch fragments**: Use `stitch_sheets` to combine `east_metric` and `west_metric` into `assembled_plan`.
3. **Extract wall axes**: Run `extract_wall_axes` to generate `wall_axes` for wall alignment.
4. **Extrude walls**: Execute `extrude_walls` to create `wall_solids`.
5. **Resolve door positions**: Use `resolve_door_positions` to map openings in model coordinates.
6. **Cut openings**: Call `cut_openings` to produce `walls_with_openings`.

## Cautions
- **Missing calibration**: Skip `calibrate_east_sheet` and `stitch_sheets` to invalidate wall assembly.
- **Resource limits**: Ensure sufficient work units (12 initially, 9 remaining) for all steps.
- **Order dependency**: `cut_openings` must follow `resolve_door_positions` and `extrude_walls`.

Current observations and environment feedback always override this skill.