# Sequential Wall Opening Cuts

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute the necessary processing steps to generate `walls_with_openings` by first extruding walls and then cutting scheduled openings.

## Possible Strategies
1. **Extrude Walls**: Use `extrude_walls` to generate full-height wall solids from available wall axes.
2. **Cut Openings**: Apply `cut_openings` to modify walls with scheduled openings, producing the required output.

## Retrieved Lessons
- **sequential-wall-door-processing**: Emphasizes sequential processing of walls and openings.
- **dependency-fp04-r05**: Confirms that `cut_openings` depends on `wall_solids` and requires prior steps like `trace_rooms` and `resolve_door_positions`.

## Execution Checklist
- **Check Inventory**: Ensure `wall_axes` (from starting stock) is available to initiate wall extrusion.
- **Run `extrude_walls`**: Generate `wall_solids` if not already present in the inventory.
- **Run `cut_openings`**: Modify walls with scheduled openings to produce `walls_with_openings`.
- **Verify Output**: Confirm `walls_with_openings` is in the confirmed inventory before publishing.

## Cautions
- **Single-Use Processing**: Do not repeat `extrude_walls` or `cut_openings` as they are single-use operations.
- **Input Availability**: Ensure `wall_solids` is available before attempting `cut_openings`.
- **Publication Requirement**: Use `publish` only when all artifacts (`walls_with_openings`, `door_positions`, etc.) are confirmed in the inventory.

Current observations and environment feedback always override this skill.