# Cut Walls with Scheduled Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls_with_openings by sequentially processing wall solids, resolving door positions, and cutting scheduled openings, using available inventory to minimize redundant processing.

## Possible Strategies
1. **Verify Wall Solids**: Check if `wall_solids` is available in the inventory. If not, use `extrude_walls` to generate it from `wall_axes`.
2. **Resolve Door Positions**: Use `resolve_door_positions` to locate openings in model coordinates.
3. **Cut Openings**: Apply `cut_openings` to modify walls with scheduled openings.
4. **Confirm Output**: Ensure `walls_with_openings` is in the confirmed inventory before publishing.

## Retrieved Lessons
- **extrude_walls**: Generates `wall_solids` from `wall_axes` when needed.
- **resolve_door_positions**: Locates openings for precise cutting.
- **cut_openings**: Directly produces `walls_with_openings` when `wall_solids` and `door_positions` are available.

## Execution Checklist
1. **Check Inventory**: Confirm `wall_solids` is present. If missing, run `extrude_walls`.
2. **Resolve Door Positions**: Execute `resolve_door_positions` to get `door_positions`.
3. **Cut Openings**: Run `cut_openings` to generate `walls_with_openings`.
4. **Publish**: Use `publish` only after `walls_with_openings` is confirmed in the inventory.

## Cautions
- **Single-Use Processing**: Do not repeat steps like `extrude_walls` or `cut_openings` once completed.
- **Work Unit Management**: Each processing step consumes 1 work unit; monitor remaining resources.
- **Inventory Dependency**: Ensure `wall_solids` and `door_positions` are available before attempting `cut_openings`.
- **Order Constraints**: Follow the sequence of `extrude_walls` → `resolve_door_positions` → `cut_openings` to maintain dependencies.

Current observations and environment feedback always override this skill.