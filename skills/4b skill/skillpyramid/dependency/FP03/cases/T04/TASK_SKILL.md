# Cut Walls with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Cut scheduled openings in walls to produce `walls_with_openings` when required, following the necessary preprocessing steps.

## Possible Strategies
1. **Extrude Walls**: Generate full-height wall solids (`wall_solids`) from the existing wall network (`wall_network`).
2. **Resolve Door Positions**: Locate scheduled openings in model coordinates using `resolve_door_positions`.
3. **Cut Openings**: Modify wall solids to include scheduled openings using `cut_openings`.
4. **Publish**: Confirm the final output via `publish` once all artifacts are validated.

## Retrieved Lessons
- **Extrude Walls**: Required to generate `wall_solids` for `cut_openings` (dependency-fp03-r16).
- **Resolve Door Positions**: Necessary to identify openings before cutting (dependency-fp03-r11).
- **Cut Openings**: Directly produces the required output `walls_with_openings` (cut_openings tool).

## Execution Checklist
- **Check Inventory**: Confirm `wall_solids` are available. If not, run `extrude_walls`.
- **Check Inventory**: Confirm `door_positions` are available. If not, run `resolve_door_positions`.
- **Run `cut_openings`**: Use `wall_solids` and `door_positions` to generate `walls_with_openings`.
- **Run `publish`**: Only after `walls_with_openings` is confirmed in the inventory.

## Cautions
- **Order Dependency**: `cut_openings` requires `wall_solids` and `door_positions` to be available. Skipping steps voids the candidate.
- **Single-Use Processing**: Repeating completed steps (e.g., `extrude_walls` after `wall_solids` is already in inventory) voids the candidate.
- **Inventory Validation**: Ensure all required outputs (`walls_with_openings`) are explicitly confirmed in the inventory before publishing.
- **Resource Constraints**: Use work units efficiently, as each processing step consumes one unit.

Current observations and environment feedback always override this skill.