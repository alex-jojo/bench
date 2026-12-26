# Build Floor Slabs for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for all enclosed rooms by first tracing room boundaries and then applying the build_floor_slabs tool.

## Possible Strategies
1. **Trace Room Boundaries**: Use the `trace_rooms` tool to identify enclosed rooms and their boundaries. This ensures accurate floor slab placement.
2. **Build Floor Slabs**: Once room boundaries are confirmed, use the `build_floor_slabs` tool to generate the required output.

## Retrieved Lessons
- **architectural-model-construction-pattern-workflow**: Emphasizes sequential processing of room data, starting with tracing boundaries before generating floor slabs.
- **dependency-fp09-r09**: Confirms that `trace_rooms` produces `room_boundaries`, which is critical for defining room boundaries. `build_floor_slabs` is applied after tracing to ensure alignment with room geometry.

## Execution Checklist
1. **Check for Room Boundaries**: Verify if `room_boundaries` are present in `available_outputs`. If not, execute `trace_rooms` to generate them.
2. **Build Floor Slabs**: Call `build_floor_slabs` to produce the target output `floor_slabs`.
3. **Validate Output**: Confirm that `floor_slabs` are in `available_outputs` after the operation.
4. **Publish Deliverable**: Use the `publish` tool to submit the deliverable only when all required artifacts (including `floor_slabs`) are confirmed in the inventory.

## Cautions
- **Avoid Redundant Processing**: Do not repeat steps already completed, as processing is single-use and irreversible.
- **Ensure Dependency Completion**: `room_boundaries` must be explicitly generated before calling `build_floor_slabs`. Skipping this step may invalidate the final output.
- **Environment Feedback**: Current observations and inventory always override this skill. Adjust steps if unexpected outputs or missing artifacts are detected.

Current observations and environment feedback always override this skill.