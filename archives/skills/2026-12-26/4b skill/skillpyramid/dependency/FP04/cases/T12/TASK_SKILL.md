# Complete Architectural Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model by sequentially applying tools to construct floors, walls, and incorporate scheduled door openings, ensuring all required outputs are present before publication.

## Possible Strategies
1. **Build Floor Slabs**: Use `build_floor_slabs` with `room_boundaries` from starting stock to generate `floor_slabs`.
2. **Process Door Openings**: Apply `cut_openings` with `wall_solids` (from starting stock) and `door_positions` (from starting stock) to create `walls_with_openings`.
3. **Finalize Model**: Verify all required outputs (`floor_slabs`, `walls_with_openings`, `assembled_plan`) are present in `available_outputs` before using `publish`.

## Retrieved Lessons
- **Sequential Tool Application**: Follow the order of `build_floor_slabs` → `cut_openings` to ensure dependencies are met.
- **Reuse Existing Outputs**: Leverage `wall_solids` and `door_positions` from starting stock to avoid redundant processing.
- **Publication Threshold**: Use `publish` only when all deliverables (`floor_slabs`, `walls_with_openings`, `assembled_plan`) are confirmed in `available_outputs`.

## Execution Checklist
1. **Confirm Starting Stock**: Verify `room_boundaries`, `wall_solids`, `door_positions`, and `assembled_plan` are present in `available_outputs`.
2. **Build Floor Slabs**: Execute `build_floor_slabs` to generate `floor_slabs` using `room_boundaries`.
3. **Cut Door Openings**: Apply `cut_openings` to modify `wall_solids` into `walls_with_openings` using `door_positions`.
4. **Validate Outputs**: Ensure `floor_slabs` and `walls_with_openings` are confirmed in `available_outputs`.
5. **Publish Model**: Use `publish` to export the complete model once all artifacts are verified.

## Cautions
- **Avoid Redundant Steps**: Do not repeat `extrude_walls` or `resolve_door_positions` as their outputs are already in starting stock.
- **Resource Constraints**: Use work units efficiently, as only 12 are available.
- **Publication Check**: Always verify all required outputs are present before calling `publish` to prevent invalid submissions.