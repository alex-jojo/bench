# Cut Walls with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls_with_openings by cutting scheduled openings in wall solids, following architectural processing rules.

## Possible Strategies
1. Use `extrude_walls` to create wall_solids if not already available.
2. Resolve door positions to locate openings in model coordinates.
3. Apply `cut_openings` to walls_solids using door_positions to produce walls_with_openings.
4. Confirm all outputs are in the inventory before publishing.

## Retrieved Lessons
- **Sequential Floor Plan Construction**: Ensure wall_solids are generated before cutting openings.
- **Dependency-fp12-r20**: Validate the sequence `extrude_walls` → `resolve_door_positions` → `cut_openings` for required outputs.

## Execution Checklist
- **Check inventory**: If `wall_solids` is not present, call `extrude_walls`.
- **Call `resolve_door_positions`**: To generate `door_positions` for opening scheduling.
- **Call `cut_openings`**: Using `wall_solids` and `door_positions` to create `walls_with_openings`.
- **Publish**: Only when `walls_with_openings` is confirmed in the inventory.

## Cautions
- Ensure `wall_solids` are available before cutting openings.
- Do not repeat completed processing steps (e.g., `extrude_walls` if already done).
- Verify all required outputs (`walls_with_openings`) are present before publishing.
- If `door_positions` are missing, `cut_openings` cannot proceed.

Current observations and environment feedback always override this skill.