# Complete Floor-Wall Model Construction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct a complete architectural model with room floors, walls, and scheduled door openings using calibrated fragments and spatial relationships.

## Possible Strategies
1. **Foundation Setup**: Build floor slabs and wall footprints from source sheets.
2. **Structural Extrusion**: Generate full-height wall solids from footprints.
3. **Spatial Calibration**: Calibrate east/west fragments and stitch into an assembled plan.
4. **Network Construction**: Extract axes, split intersections, and weld endpoints for wall network.
5. **Door Integration**: Resolve door positions and cut openings in wall solids.
6. **Final Assembly**: Ensure all artifacts are present before publication.

## Retrieved Lessons
- **Wall Network Calibration**: Requires `split_intersections` and `weld_endpoints` after axis extraction (from dependency-fp09-r18).
- **Extrusion Dependency**: `extrude_walls` must complete before `cut_openings` (from dependency-fp09-r04).
- **Calibration Sequence**: East/west sheets must be calibrated before stitching (from dependency-fp09-r09).
- **Door Positioning**: `resolve_door_positions` depends on wall_network (from dependency-fp09-r16).

## Execution Checklist
1. **Verify Starting Stock**: Confirm `source_sheets` is available (initial observation).
2. **Build Floor Slabs**: Execute `build_floor_slabs` → produces `floor_slabs`.
3. **Construct Wall Footprints**: Run `build_wall_footprints` → produces `wall_footprints`.
4. **Extrude Walls**: Use `extrude_walls` → produces `wall_solids` (required for `cut_openings`).
5. **Calibrate Fragments**: 
   - Run `calibrate_east_sheet` → produces `east_metric`.
   - Run `calibrate_west_sheet` → produces `west_metric`.
6. **Assemble Plan**: Execute `stitch_sheets` → produces `assembled_plan`.
7. **Extract Axes**: Use `extract_wall_axes` → produces `wall_axes`.
8. **Split Intersections**: Run `split_intersections` → produces `split_axes`.
9. **Weld Endpoints**: Execute `weld_endpoints` → produces `wall_network` (required for `resolve_door_positions`).
10. **Resolve Door Positions**: Use `resolve_door_positions` → produces `door_positions`.
11. **Cut Openings**: Apply `cut_openings` → produces `walls_with_openings` (requires `wall_solids` and `door_positions`).
12. **Finalize**: Use `publish` when `floor_slabs`, `walls_with_openings`, and `assembled_plan` are confirmed in inventory.

## Cautions
- **No Repeats**: Avoid recalibrating fragments or rebuilding floor slabs if already completed.
- **Order Critical**: `extrude_walls` must precede `cut_openings`; `weld_endpoints` requires `split_intersections`.
- **Calibration Dependency**: Skip `stitch_sheets` if `assembled_plan` is already in starting_stock.
- **Publication Check**: Confirm all required outputs (`floor_slabs`, `walls_with_openings`, `assembled_plan`) are present before using `publish`.
- **Resource Limits**: Monitor remaining calls (14) and work units (12) to avoid exceeding limits.

Current observations and environment feedback always override this skill.