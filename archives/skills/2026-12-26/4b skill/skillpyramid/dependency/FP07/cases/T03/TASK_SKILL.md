# Build Floor Slabs for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room by leveraging existing wall network and tracing room boundaries.

## Possible Strategies
1. **Trace Rooms**: Identify room boundaries using the wall network.
2. **Build Floor Slabs**: Use room boundaries and wall network to generate floor slabs.

## Retrieved Lessons
- **trace_rooms**: Extracts room boundaries from the wall network.
- **build_floor_slabs**: Produces floor slabs using room boundaries and wall network.

## Execution Checklist
- **Check**: `wall_network` is available (from starting_stock).
- **Action**: Call `trace_rooms` to extract room boundaries.
- **Check**: `room_boundaries` is confirmed in available_outputs.
- **Action**: Call `build_floor_slabs` with `room_boundaries` and `wall_network`.
- **Check**: `floor_slabs` is confirmed in available_outputs.
- **Action**: Call `publish` to submit the deliverable.

## Cautions
- Ensure `room_boundaries` are correctly identified before building floor slabs.
- Verify that `wall_network` is fully integrated and validated.
- Avoid reprocessing completed steps (e.g., `build_floor_slabs` once executed).
- Monitor work units and remaining calls to stay within resource limits.