# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Locate scheduled door openings in model coordinates using existing structural and spatial data from the supplied drawing.

## Possible Strategies
1. Verify that required inputs (wall axes, wall network) are available in the starting stock.
2. Execute the `resolve_door_positions` tool to map door openings to model coordinates.
3. Confirm the output `door_positions` is generated and confirm it meets acceptance criteria before publishing.

## Retrieved Lessons
- **construct-floor-plan-model**: Integrates structural components (walls, axes) with spatial data (room boundaries) to create a coherent framework.
- **sequential-integration-of-structural-and-spatial-components**: Ensures processing steps (wall axes → wall network → door resolution) are executed in order to avoid voiding the candidate.

## Execution Checklist
1. **Check Inventory**: Confirm `wall_axes` and `wall_network` are present in the starting stock (they are).
2. **Execute Tool**: Call `resolve_door_positions` to generate `door_positions` (produces: `door_positions`).
3. **Verify Output**: Ensure `door_positions` is confirmed in the inventory after processing.
4. **Publish**: Use `publish` only when `door_positions` is confirmed and all required artifacts are present.

## Cautions
- **Input Dependency**: Ensure `wall_axes` and `wall_network` are available before calling `resolve_door_positions`.
- **Work Unit Usage**: `resolve_door_positions` costs 1 work unit. Monitor remaining resources (12 → 11 after execution).
- **Single-Use Processing**: Do not repeat `resolve_door_positions` after it has been executed.
- **Publication Timing**: `publish` can only be called when `door_positions` is confirmed in the inventory.

Current observations and environment feedback always override this skill.