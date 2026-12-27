# Complete Floor-Wall Model

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Complete a floor-plan model by integrating calibrated sheets, resolving door openings, assembling walls and floors, and publishing the final deliverable.

## Possible Strategies
1. **Calibrate Fragments**: Use `calibrate_east_sheet` and `calibrate_west_sheet` to align fragments if not already pre-calibrated.
2. **Stitch Sheets**: Use `stitch_sheets` to combine fragments into a unified plan.
3. **Extract Wall Axes**: Use `extract_wall_axes` to define wall relationships.
4. **Resolve Door Positions**: Use `resolve_door_positions` to locate openings.
5. **Assemble Walls**: Use `cut_openings`, `extrude_walls`, and `build_floor_slabs` to finalize structures.
6. **Publish**: Use `publish` only when all required outputs are confirmed.

## Retrieved Lessons
- **Calibration**: Avoid redundant calibration if `assembled_plan` is already in starting stock (e.g., `metric_mosaic`).
- **Order Dependency**: `resolve_door_positions` must precede `cut_openings`, which precedes `extrude_walls`.
- **Resource Management**: Monitor `work_units` and `remaining_calls` to avoid irreversible failures.

## Execution Checklist
1. **Calibrate Fragments**: If `assembled_plan` is not in starting stock, run `calibrate_east_sheet` and `calibrate_west_sheet`.
2. **Stitch Sheets**: Run `stitch_sheets` to create `assembled_plan` if fragments are unaligned.
3. **Extract Wall Axes**: Run `extract_wall_axes` to generate `wall_axes`.
4. **Resolve Door Positions**: Run `resolve_door_positions` to produce `door_positions`.
5. **Cut Openings**: Run `cut_openings` to generate `walls_with_openings`.
6. **Extrude Walls**: Run `extrude_walls` to create `wall_solids`.
7. **Build Floors**: Run `build_floor_slabs` to produce `floor_slabs`.
8. **Publish**: Run `publish` only when `assembled_plan`, `floor_slabs`, `wall_solids`, and `door_positions` are confirmed.

## Cautions
- **Single-Use Processing**: Do not repeat steps like `extrude_walls` or `build_floor_slabs` once completed.
- **Input Availability**: Ensure all required inputs (e.g., `wall_axes`, `door_positions`) are present before proceeding.
- **Resource Constraints**: Track `work_units` and `remaining_calls` to avoid exceeding limits.
- **Order Sensitivity**: Follow the sequence `resolve_door_positions → cut_openings → extrude_walls` to ensure compatibility.

Current observations and environment feedback always override this skill.