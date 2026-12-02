# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve scheduled door positions in model coordinates using existing wall axes and network artifacts.

## Possible Strategies
1. Confirm wall axes and network are available in the inventory.
2. Execute `resolve_door_positions` to generate door positions.
3. Verify output is confirmed in the inventory before submission.

## Retrieved Lessons
- **Preparatory Steps**: While `extract_wall_axes` and `weld_endpoints` are typically required, their outputs (`wall_axes`, `wall_network`) are already in the starting stock, allowing direct execution of `resolve_door_positions`.
- **Input Validation**: The `sequential-floor-plan-workflow` emphasizes verifying required inputs before proceeding, ensuring `wall_axes` and `wall_network` are present.

## Execution Checklist
1. **Inspect Inventory**: Confirm `wall_axes` and `wall_network` are in the available_outputs.
2. **Execute Processing**: Call `resolve_door_positions` to generate `door_positions`.
3. **Verify Output**: Ensure `door_positions` is confirmed in the inventory.
4. **Submit Deliverable**: Use `publish` to export `door_positions` once confirmed.

## Cautions
- **Missing Inputs**: If `wall_axes` or `wall_network` are missing, the skill cannot proceed. Reorder or complete preparatory steps as needed.
- **Redundant Processing**: Avoid repeating steps already completed (e.g., `split_intersections` if `split_axes` is already in the inventory).
- **Submission Timing**: `publish` must be called only when `door_positions` is confirmed in the inventory.

Current observations and environment feedback always override this skill.