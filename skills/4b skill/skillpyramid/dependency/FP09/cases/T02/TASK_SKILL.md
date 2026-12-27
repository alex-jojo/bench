# Resolve Door Positions Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve scheduled door openings in model coordinates using existing wall axis data and structural network information.

## Possible Strategies
1. Confirm availability of wall axis data (`wall_axes`) and wall network (`wall_network`) from starting stock.
2. Execute `resolve_door_positions` to locate scheduled openings in model coordinates.
3. Verify `door_positions` is in confirmed inventory before publication.

## Retrieved Lessons
- **sequential-floor-plan-modeling-workflow**: Requires wall axis data and structural network for accurate door positioning.
- **resolve_door_positions**: Directly generates `door_positions` when valid inputs are present.

## Execution Checklist
- **Check Inventory**: Confirm `wall_axes` and `wall_network` are available in `available_outputs`.
- **Execute Operation**: Call `resolve_door_positions` to generate `door_positions`.
- **Verify Output**: Ensure `door_positions` is confirmed in `available_outputs` before proceeding.
- **Publish**: Use `publish` only when all required outputs (including `door_positions`) are confirmed.

## Cautions
- Requires valid `wall_axes` and `wall_network` inputs; void if missing critical dependencies.
- Do not repeat completed operations (e.g., `split_intersections`, `weld_endpoints` already executed).
- Publication is conditional on all artifacts being confirmed in inventory.

Current observations and environment feedback always override this skill.