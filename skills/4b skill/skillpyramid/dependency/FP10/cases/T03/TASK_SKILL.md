# Floor Plan Floor Slab Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room using existing wall network and axis data from the starting stock.

## Possible Strategies
1. **Direct Generation**: Use the available `wall_network` and `split_axes` from starting stock to directly call `build_floor_slabs`.
2. **Validation**: Confirm that all required inputs (wall network, room boundaries) are present before executing the final step.

## Retrieved Lessons
- **dependency-fp10-r03**: The sequence `split_intersections → weld_endpoints → trace_rooms → build_floor_slabs` is validated for generating `floor_slabs`, but this skill skips earlier steps since `wall_network` is already available.
- **dependency-fp10-r06**: `build_floor_slabs` must be explicitly called after wall network preparation to produce `floor_slabs`.

## Execution Checklist
1. **Confirm Inputs**: Verify that `wall_network` and `split_axes` are present in the inventory (they are in starting stock).
2. **Execute Tool**: Call `build_floor_slabs` to generate `floor_slabs`.
3. **Validate Output**: Check that `floor_slabs` is confirmed in `available_outputs`.
4. **Submit Deliverable**: Use `publish` to finalize the work order when all artifacts are validated.

## Cautions
- Requires valid `wall_network` data; incomplete data may necessitate additional axis processing.
- Ensure no missing dependencies (e.g., `room_boundaries`) exist in the inventory.
- Resource constraints (work units) may limit parallel operations; prioritize critical steps first.

Current observations and environment feedback always override this skill.