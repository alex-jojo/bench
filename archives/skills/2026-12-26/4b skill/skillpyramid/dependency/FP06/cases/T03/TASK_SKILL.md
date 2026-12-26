# Floor-Plan Room Floor Slabs Construction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room using existing architectural data and required processing steps.

## Possible Strategies
1. **Trace Room Boundaries**: Use `trace_rooms` to identify room boundaries from the existing wall network.
2. **Validate Wall Network**: Confirm that `wall_network` is present and valid (already confirmed in starting stock).
3. **Build Floor Slabs**: Execute `build_floor_slabs` to generate the required output.

## Retrieved Lessons
- **trace_rooms**: Identify room boundaries for floor slab placement.
- **build_floor_slabs**: Directly generate floor slabs from room boundaries.
- **wall_network**: Ensure structural connectivity is validated (already confirmed in starting stock).

## Execution Checklist
1. **Check for Room Boundaries**: If `room_boundaries` are not present in `available_outputs`, call `trace_rooms`.
2. **Execute Floor Slab Construction**: Call `build_floor_slabs` to produce `floor_slabs`.
3. **Confirm Output Availability**: Verify `floor_slabs` is in `available_outputs`.
4. **Publish Result**: Call `publish` only after all required artifacts (`floor_slabs`) are confirmed.

## Cautions
- **Resource Constraints**: Use work units efficiently; `build_floor_slabs` consumes 1 work unit.
- **Avoid Redundancy**: Do not reprocess completed outputs (e.g., `wall_network` is already validated).
- **Dependency Checks**: Ensure `room_boundaries` are available before calling `build_floor_slabs`.
- **Submission Requirements**: `publish` is irreversible and requires all artifacts to be confirmed in `available_outputs`.

Current observations and environment feedback always override this skill.