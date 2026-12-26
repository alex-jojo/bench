# Walls with Openings Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the deliverable `walls_with_openings` by processing wall solids with scheduled openings, leveraging existing plan components and required tools.

## Possible Strategies
1. **Confirm Wall Solids**: Check if `wall_solids` are available in the inventory. If not, use `extrude_walls` to generate them from `wall_axes` and `split_axes`.
2. **Resolve Door Positions**: Use `resolve_door_positions` to locate openings in model coordinates, ensuring accurate cutting.
3. **Cut Scheduled Openings**: Apply `cut_openings` to the generated `wall_solids` to produce the final deliverable `walls_with_openings`.
4. **Publish**: Finalize the work order only when `walls_with_openings` is confirmed in the inventory.

## Retrieved Lessons
- **Extrude Walls**: If `wall_solids` are missing, use `extrude_walls` with `wall_axes` and `split_axes` (already in starting stock).
- **Resolve Door Positions**: This step is critical for accurate opening placement, even if `door_positions` are not in the starting stock.
- **Cut Openings**: Directly produces `walls_with_openings`, the required deliverable.

## Execution Checklist
1. **Check Inventory**: Confirm `wall_solids` are present. If not:
   - **Command**: `extrude_walls` (requires `wall_axes` and `split_axes` from starting stock).
2. **Resolve Door Positions**:
   - **Command**: `resolve_door_positions` (uses `wall_network` derived from `wall_axes` and `split_axes`).
3. **Cut Openings**:
   - **Command**: `cut_openings` (requires `wall_solids` from previous step).
4. **Publish**:
   - **Command**: `publish` (only when `walls_with_openings` is confirmed in the inventory).

## Cautions
- **Resource Management**: Ensure sufficient work units (12) and calls (14) are available for each step. Reusing completed tools is prohibited.
- **Dependency Order**: `extrude_walls` must precede `resolve_door_positions` and `cut_openings`.
- **Inventory Reuse**: Leverage starting stock (`wall_axes`, `split_axes`) to avoid redundant processing.
- **Finalization**: Publication is valid only when all required outputs (`walls_with_openings`) are confirmed.

Current observations and environment feedback always override this skill.