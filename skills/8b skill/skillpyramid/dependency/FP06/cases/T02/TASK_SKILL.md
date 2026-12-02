# Resolve Door Positions Dependency

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates by validating required artifacts (`assembled_plan` and `wall_network`) before executing `resolve_door_positions`.

## Possible Strategies
1. Confirm availability of `assembled_plan` (from `stitch_sheets`) and `wall_network` (from `weld_endpoints`) in the inventory.
2. Execute `resolve_door_positions` to generate `door_positions`.
3. Use `publish` to submit the deliverable once `door_positions` is confirmed.

## Retrieved Lessons
- **validate-door-prerequisites**: Ensures `wall_solids` and `assembled_plan` are available, but this task uses `wall_network` instead of `wall_solids` due to starting stock.
- **dependency-fp06-r01**: Confirms `assembled_plan` and `wall_network` are critical for successful `resolve_door_positions`.
- **resolve-door-positions-before-publication**: Requires prerequisite validation before submission to avoid publication failures.

## Execution Checklist
- **Check Inventory**: Confirm `assembled_plan` and `wall_network` are present (starting_stock includes these).
- **Execute `resolve_door_positions`**: Use the tool to generate `door_positions` (no explicit inputs required per tool description).
- **Submit via `publish`**: Only call `publish` when `door_positions` is confirmed in inventory.

## Cautions
- Fails if `assembled_plan` or `wall_network` is missing from inventory.
- Avoid using `validate-door-prerequisites` if `wall_solids` is not available (starting_stock does not include it).
- Ensure no redundant processing of completed steps (e.g., `stitch_sheets` or `weld_endpoints` must have already run).

Current observations and environment feedback always override this skill.