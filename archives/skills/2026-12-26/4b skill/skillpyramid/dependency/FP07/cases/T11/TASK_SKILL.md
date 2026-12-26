# Build Floor Slabs for Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room using available plan data and required tools.

## Possible Strategies
1. Use `trace_rooms` to extract room boundaries from the assembled plan.
2. Extract wall axes from the plan to create a wall network.
3. Weld wall axes into a coherent network.
4. Build floor slabs using room boundaries and wall network.

## Retrieved Lessons
- **trace_rooms**: Extracts room boundaries from the plan.
- **extract_wall_axes**: Identifies wall axes across the plan.
- **weld_endpoints**: Joins wall axes into a network.
- **build_floor_slabs**: Produces floor slabs using room boundaries and wall network.

## Execution Checklist
1. **Check for room_boundaries**: If not available, run `trace_rooms` on the assembled_plan.
2. **Check for wall_axes**: If not available, run `extract_wall_axes`.
3. **Check for wall_network**: If not available, run `weld_endpoints` on wall_axes.
4. **Run build_floor_slabs**: Use room_boundaries and wall_network to generate floor_slabs.
5. **Publish**: Confirm floor_slabs are in inventory and call `publish`.

## Cautions
- Ensure sufficient work units (12 available) for all steps.
- Avoid redundant processing of already completed tools.
- Verify that all required outputs (room_boundaries, wall_network) are present before building slabs.
- If `trace_rooms` or `extract_wall_axes` fail, reattempt with updated plan data.

Current observations and environment feedback always override this skill.