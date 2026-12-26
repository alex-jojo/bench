# Door Position Resolution from Assembled Plan

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates using an assembled plan and metric mosaic to fulfill the target deliverable.

## Possible Strategies
1. Verify `assembled_plan` and `metric_mosaic` are available from starting stock.
2. Use `resolve_door_positions` directly if prerequisites are met, as it directly produces `door_positions`.
3. If prerequisites are missing, follow the sequence: `extract_wall_axes → split_intersections → weld_endpoints → trace_rooms` to ensure spatial alignment before resolving door positions.

## Retrieved Lessons
- **dependency-fp12-r01**: Requires `calibrate_mosaic → extract_wall_axes → split_intersections → weld_endpoints → trace_rooms → resolve_door_positions` for accurate door positioning. However, since `metric_mosaic` is already in starting stock, some steps may be redundant.
- **dependency-fp12-r09**: Emphasizes that `walls_with_openings` (via `extrude_walls` and `cut_openings`) is critical for openings, but this skill focuses on door positions, not full wall assembly.
- **dependency-fp12-r12**: Validates the sequence `trace_rooms → resolve_door_positions` for finalizing door positions, aligning with this skill's goal.

## Execution Checklist
- **Check Inventory**: Confirm `assembled_plan` and `metric_mosaic` are present (starting stock).
- **Resolve Door Positions**: Execute `resolve_door_positions` to generate `door_positions`.
- **Verify Completion**: Ensure `door_positions` is in the confirmed inventory before using `publish`.

## Cautions
- **Missing Prerequisites**: If `wall_axes` or `room_boundaries` are missing, additional steps like `extract_wall_axes` or `trace_rooms` may be required before `resolve_door_positions`.
- **Redundant Steps**: The `metric_mosaic` in starting stock may reduce the need for `calibrate_mosaic`, but verify alignment requirements.
- **Resource Limits**: Ensure remaining calls and work units are sufficient for all steps (starting with 14 calls and 12 work units).

Current observations and environment feedback always override this skill.