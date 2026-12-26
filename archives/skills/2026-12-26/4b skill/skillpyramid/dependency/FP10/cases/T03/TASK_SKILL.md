# Floor-Plan Slab Construction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room using existing plan data and required processing sequences.

## Possible Strategies
1. **Trace Room Boundaries**: Use `trace_rooms` to identify room boundaries.
2. **Resolve Door Positions**: Locate door openings in model coordinates.
3. **Cut Openings**: Incorporate scheduled openings into wall solids.
4. **Build Floor Slabs**: Generate floor slabs tied to room boundaries.

## Retrieved Lessons
- **Hierarchical Processing**: Follow the sequence of wall axes → wall network → room boundaries → floor slabs (sequential-floor-plan-construction).
- **Resource Optimization**: Avoid recalibrating already assembled plan fragments (dependency-fp10-r14).
- **Plan Assembly**: Ensure wall network and room boundaries are fully processed before slab generation (dependency-fp10-r10).

## Execution Checklist
1. **Confirm Room Boundaries**: Run `trace_rooms` to generate `room_boundaries` (required for `build_floor_slabs`).
2. **Resolve Door Positions**: Execute `resolve_door_positions` to locate door openings.
3. **Cut Scheduled Openings**: Use `cut_openings` to create `walls_with_openings` based on door positions.
4. **Build Floor Slabs**: Apply `build_floor_slabs` to generate `floor_slabs` using room boundaries and wall network data.
5. **Verify Inventory**: Ensure `floor_slabs` is in the confirmed inventory before publishing.

## Cautions
- **Avoid Recalibration**: Do not use `calibrate_east_sheet` or `calibrate_west_sheet` if `assembled_plan` is already in starting stock.
- **Dependency Checks**: Ensure `wall_network` (from starting stock) and `room_boundaries` (from `trace_rooms`) are present before building slabs.
- **Single-Use Processing**: Do not repeat steps like `weld_endpoints` or `extrude_walls` once completed.
- **Submission Criteria**: Use `publish` only when all required outputs (`floor_slabs`, `walls_with_openings`, etc.) are confirmed in the inventory.

Current observations and environment feedback always override this skill.