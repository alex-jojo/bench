# Resolve Door Positions Sequentially

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve scheduled door positions in model coordinates using pre-established wall axes and network, leveraging starting stock outputs and sequential processing.

## Possible Strategies
1. Confirm wall axes (`wall_axes`) and split axes (`split_axes`) are available in starting stock.
2. Execute `resolve_door_positions` to generate `door_positions`.
3. Verify `door_positions` is confirmed in `available_outputs`.
4. Use `publish` to finalize the deliverable when all requirements are met.

## Retrieved Lessons
- **dependency-fp05-r01**: Requires `wall_axes` and `wall_network` for accurate door positioning.
- **sequence-based-floor-plan-assembly**: Emphasizes sequential tool application (axes → network → door resolution).
- **dependency-fp05-r11**: Confirms `resolve_door_positions` is the designated tool for generating `door_positions` when inputs are available.

## Execution Checklist
1. **Check Inputs**: Confirm `wall_axes` and `split_axes` are in `available_outputs` (already present in starting stock).
2. **Execute Tool**: Call `resolve_door_positions` to produce `door_positions`.
3. **Verify Output**: Ensure `door_positions` is confirmed in `available_outputs`.
4. **Publish**: Use `publish` to export the deliverable when all artifacts are validated.

## Cautions
- Ensure no missing inputs (e.g., `wall_axes` or `split_axes`) before executing `resolve_door_positions`.
- Verify resource constraints (work units) before processing.
- Avoid repeating prior steps (e.g., `extrude_walls` or `calibrate_east_sheet`) as they are already completed.
- Publication is only valid when `door_positions` is confirmed in `available_outputs`.

Current observations and environment feedback always override this skill.