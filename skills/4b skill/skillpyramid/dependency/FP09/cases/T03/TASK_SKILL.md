# Build Floor Slabs for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room using the wall network and existing plan data. The `build_floor_slabs` tool directly produces the required output.

## Possible Strategies
1. **Confirm Structural Data**: Ensure `wall_network`, `split_axes`, and `wall_axes` are available from starting_stock.
2. **Trace Rooms**: Execute `trace_rooms` to derive `room_boundaries` if not already present.
3. **Build Slabs**: Use `build_floor_slabs` to generate floor slabs for enclosed rooms.
4. **Publish**: Submit the final deliverable via `publish` after verifying `floor_slabs` is in the inventory.

## Retrieved Lessons
- **floor-plan-modeling-sequence**: Follow sequential steps including `trace_rooms` and `build_floor_slabs` to ensure dependencies are met.
- **sequential-floor-plan-modeling-workflow**: Use standardized procedures to align fragments, extract axes, and finalize outputs.
- **dependency-fp09-r02**: `build_floor_slabs` requires `room_boundaries` (from `trace_rooms`) and `assembled_plan` (from starting_stock).

## Execution Checklist
1. **Check Inputs**: Confirm `wall_network`, `split_axes`, and `wall_axes` are in `available_outputs`.
2. **Trace Rooms**: If `room_boundaries` is not present, execute `trace_rooms` to generate it.
3. **Build Floor Slabs**: Run `build_floor_slabs` to produce `floor_slabs`.
4. **Verify Output**: Ensure `floor_slabs` is confirmed in `available_outputs`.
5. **Publish**: Use `publish` to finalize the deliverable only after all artifacts are validated.

## Cautions
- **Input Verification**: Ensure `room_boundaries` is available before executing `build_floor_slabs`.
- **Single-Use Tools**: Do not repeat `build_floor_slabs` as it is single-use.
- **Inventory Check**: Only call `publish` when `floor_slabs` is confirmed in the inventory.
- **Starting Stock**: Leverage `assembled_plan` and `wall_network` from starting_stock to avoid redundant calibration steps.