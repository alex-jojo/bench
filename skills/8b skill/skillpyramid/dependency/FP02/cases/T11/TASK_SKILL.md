# Floor Slab Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver floor slabs for all enclosed rooms using an assembled plan and required processing steps, ensuring compliance with resource constraints.

## Possible Strategies
1. Use `assembled_plan` to trace room boundaries via `trace_rooms`
2. Sequentially build floor slabs using `build_floor_slabs` after room boundaries are defined
3. Verify inventory completeness before final submission

## Retrieved Lessons
- **Sequential Processing**: `trace_rooms` must precede `build_floor_slabs` (dependency-fp02-r11)
- **Publication Dependency**: `floor_slabs` is a mandatory precondition for `publish` (dependency-fp02-r08)
- **Resource Management**: Monitor work_units (12 available) and remaining_calls (14) throughout the workflow

## Execution Checklist
- [ ] Confirm `assembled_plan` is in inventory (starting stock)
- [ ] Execute `trace_rooms` to produce `room_boundaries`
- [ ] Verify `room_boundaries` exists in inventory
- [ ] Run `build_floor_slabs` to generate required output
- [ ] Check inventory contains `floor_slabs` before using `publish`
- [ ] Ensure no missing dependencies (e.g., `wall_network` from prior steps)
- [ ] Confirm work_units sufficient for all operations (12 available)
- [ ] Use `inspect` to verify resource state before final submission

## Cautions
- Do not skip `trace_rooms` - room boundaries are critical for slab construction
- Monitor remaining_calls (14 available) to avoid exceeding call limits
- Verify all required outputs (e.g., `wall_network`, `room_boundaries`) are present before building slabs
- Do not attempt `publish` without explicit `floor_slabs` in inventory
- Be aware of potential calibration steps (e.g., `calibrate_east_sheet`) that might be required but not tested in this workflow

Current observations and environment feedback always override this skill.