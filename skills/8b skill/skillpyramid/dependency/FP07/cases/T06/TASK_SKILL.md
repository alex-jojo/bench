# Door Position Resolution Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates by sequentially preparing wall structures and leveraging existing metric calibrations.

## Possible Strategies
1. Extract wall axes from the plan
2. Split axes at intersections to create a structured network
3. Weld endpoints to form a coherent wall network
4. Build wall footprints to define structural boundaries
5. Trace enclosed rooms to establish spatial relationships
6. Resolve door positions using the complete wall network and room boundaries

## Retrieved Lessons
- **Wall Network Integrity**: Must extract axes (`extract_wall_axes`), split intersections (`split_intersections`), and weld endpoints (`weld_endpoints`) to create a valid wall network (`wall_network`) before resolving door positions.
- **Room Boundaries**: Building wall footprints (`build_wall_footprints`) and tracing rooms (`trace_rooms`) are required to define spatial relationships necessary for accurate door placement.
- **Calibration Independence**: Existing metric calibrations (`east_metric`, `west_metric`, `assembled_plan`) in starting stock eliminate the need for recalibration steps.

## Execution Checklist
- Confirm `wall_axes` exists (from `extract_wall_axes`)
- Verify `split_axes` is available (from `split_intersections`)
- Ensure `wall_network` is present (from `weld_endpoints`)
- Check `wall_footprints` is completed (from `build_wall_footprints`)
- Validate `room_boundaries` exists (from `trace_rooms`)
- Execute `resolve_door_positions` when all prerequisites are met
- Use `publish` only when `door_positions` is confirmed in inventory

## Cautions
- Missing any intermediate output (e.g., `wall_network`) will prevent accurate door position resolution
- Calibration steps (`calibrate_east_sheet`, `calibrate_west_sheet`) are unnecessary due to existing `assembled_plan` in starting stock
- Ensure all required outputs are present before attempting final submission
Current observations and environment feedback always override this skill.