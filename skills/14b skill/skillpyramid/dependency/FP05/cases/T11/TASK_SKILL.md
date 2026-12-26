# Deliver Room Floors

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs (`floor_slabs`) for enclosed rooms by leveraging preprocessed drawing fragments and wall network construction.

## Possible Strategies
1. Confirm assembled_plan and metric calibrations are in starting_stock.
2. Extract wall axes and construct a connected wall network.
3. Trace room boundaries using the wall network.
4. Build floor slabs from validated room boundaries.
5. Publish only when all required outputs are confirmed.

## Retrieved Lessons
- **dependency-fp05-r13** emphasizes that wall network reuse is critical for room boundary tracing, but floor slabs must be explicitly generated as the final output.
- **dependency-fp05-r03** confirms that `floor_slabs` must be produced before attempting to publish, as their absence caused prior failures.
- **dependency-fp05-r12** establishes that `trace_rooms` depends on `wall_network` and `assembled_plan`, which are prerequisites for floor slab construction.

## Execution Checklist
1. **Inspect** available_outputs to confirm `assembled_plan`, `east_metric`, and `west_metric` are present in starting_stock.
2. **Extract wall axes** using `extract_wall_axes` to generate `wall_axes` (required for wall network construction).
3. **Split intersections** using `split_intersections` if `wall_axes` contains unprocessed crossings.
4. **Weld endpoints** using `weld_endpoints` to produce a connected `wall_network` (prerequisite for room tracing).
5. **Trace rooms** using `trace_rooms` with `wall_network` and `assembled_plan` to generate `room_boundaries`.
6. **Build floor slabs** using `build_floor_slabs` with `room_boundaries` as input.
7. **Publish** only when `floor_slabs` is confirmed in available_outputs.

## Cautions
- Do not repeat prior processing steps (e.g., re-running `weld_endpoints`) as it would void the candidate.
- Ensure `room_boundaries` are explicitly generated via `trace_rooms`—do not assume they exist in starting_stock.
- Verify `assembled_plan` integrity before executing `trace_rooms`, as it defines room geometry.
- Publication must occur only after `floor_slabs` is confirmed; missing this step results in task failure.

Current observations and environment feedback always override this skill.