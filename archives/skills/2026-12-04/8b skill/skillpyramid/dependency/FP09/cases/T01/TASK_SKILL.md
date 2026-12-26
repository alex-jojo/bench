# Complete Floor-Wall Model Construction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct a complete architectural model with calibrated floors and walls, including all scheduled door openings, using sequential processing and reusable workflows.

## Possible Strategies
1. **Trace rooms** to define boundaries and generate room_boundaries.
2. **Build floor slabs** using room_boundaries and source_sheets.
3. **Construct wall footprints** and extrude to full height (wall_solids).
4. **Calibrate east/west fragments** and assemble the plan (assembled_plan).
5. **Resolve door positions** in model coordinates using pre-existing door_positions.
6. **Cut openings** in wall_solids to produce walls_with_openings.
7. **Publish** the complete model once all artifacts are available.

## Retrieved Lessons
- **Wall Openings Workflow**: Use `extrude_walls`, `resolve_door_positions`, and `cut_openings` to generate walls_with_openings (from `wall-openings-workflow`).
- **Floor Slab Construction**: Ensure `floor_slabs` are built from `room_boundaries` (from `dependency-fp09-r03`).
- **Model Assembly**: Stitch source_sheets into `assembled_plan` and calibrate fragments (from `dependency-fp09-r09`).
- **Sequential Processing**: Prioritize floor/wall construction before opening modifications (from `dependency-fp09-r18`).

## Execution Checklist
- **Trace Rooms**: Use `trace_rooms` to generate `room_boundaries` (required for floor slabs and wall alignment).
- **Build Floor Slabs**: Execute `build_floor_slabs` with `room_boundaries` to produce `floor_slabs` (1 work unit).
- **Build Wall Footprints**: Run `build_wall_footprints` to create wall foundations (1 work unit).
- **Extrude Walls**: Apply `extrude_walls` to `wall_network` (from `split_axes`/`weld_endpoints`) to generate `wall_solids` (1 work unit).
- **Resolve Door Positions**: Use `resolve_door_positions` to confirm `door_positions` (already in inventory, no cost).
- **Cut Openings**: Execute `cut_openings` with `wall_solids` and `door_positions` to produce `walls_with_openings` (1 work unit).
- **Calibrate Fragments**: Run `calibrate_east_sheet` and `calibrate_west_sheet` to generate `east_metric`/`west_metric` (2 work units).
- **Stitch Sheets**: Use `stitch_sheets` on `source_sheets` to create `assembled_plan` (1 work unit).
- **Publish**: Call `publish` only when `floor_slabs`, `walls_with_openings`, and `assembled_plan` are in inventory (0 work units).

## Cautions
- **Work Unit Limits**: Total 5 steps (12 units available; 5 used, 7 remaining).
- **Prerequisite Checks**: Ensure `wall_network` exists before `extrude_walls`, and `room_boundaries` before `build_floor_slabs`.
- **No Repeats**: Avoid recalibrating fragments or rebuilding slabs once completed.
- **Submission Condition**: Confirm all required outputs (`floor_slabs`, `walls_with_openings`, `assembled_plan`) are in `available_outputs` before using `publish`.
Current observations and environment feedback always override this skill.