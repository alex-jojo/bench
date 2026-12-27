# Deliver Floor Slabs for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver floor slabs for every enclosed room using the assembled plan and required tools, ensuring all artifacts are confirmed in the inventory before submission.

## Possible Strategies
1. Confirm the availability of the assembled plan from starting stock.
2. Extract room boundaries via `trace_rooms` if not already present.
3. Use `build_floor_slabs` to generate slabs for enclosed rooms.
4. Verify the output is confirmed in `available_outputs`.
5. Submit the deliverable via `publish`.

## Retrieved Lessons
- **floor-plan-modeling-sequence**: Ensures calibration, stitching, and structural setup are aligned with the required output.
- **sequential-floor-plan-modeling-workflow**: Follows a standardized sequence to avoid redundant steps and ensure all dependencies are met.
- **dependency-fp09-r02**: Confirms that `build_floor_slabs` requires `room_boundaries` and `assembled_plan`, both of which are critical for successful slab generation.

## Execution Checklist
1. **Confirm Assembled Plan**: Check that `assembled_plan` is available in `available_outputs` (from starting stock).
2. **Extract Room Boundaries**: If `room_boundaries` is not present, execute `trace_rooms` to generate it.
3. **Build Floor Slabs**: Run `build_floor_slabs` using `assembled_plan` and `room_boundaries` as inputs.
4. **Verify Output**: Ensure `floor_slabs` is confirmed in `available_outputs` after `build_floor_slabs`.
5. **Submit Deliverable**: Use `publish` only when all required artifacts (`floor_slabs`) are in the confirmed inventory.

## Cautions
- **Redundant Calibration**: Avoid recalibrating fragments if they are already in starting stock (e.g., `east_metric`, `west_metric`).
- **Missing Room Boundaries**: If `room_boundaries` is missing, execute `trace_rooms` before proceeding to `build_floor_slabs`.
- **Inventory Verification**: Always check `available_outputs` before calling `publish` to ensure all required artifacts are present.
- **Single-Use Tools**: Do not repeat processing steps that have already been executed, as this voids the candidate and ends the order.

Current observations and environment feedback always override this skill.