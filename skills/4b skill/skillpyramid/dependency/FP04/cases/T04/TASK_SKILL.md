# Sequential Wall Opening Cutting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls with all scheduled openings cut using available tools and starting stock outputs.

## Possible Strategies
1. **Check Inventory**: Verify if `wall_solids` is available in the starting stock.
2. **Extrude Walls**: If `wall_solids` is missing, use `extrude_walls` to generate it.
3. **Cut Openings**: Apply `cut_openings` to modify walls with scheduled openings.
4. **Publish**: Confirm all artifacts (walls_with_openings, door_positions, etc.) are in inventory before submission.

## Retrieved Lessons
- **sequential-wall-door-processing**: Emphasizes sequential steps (extrude, trace, resolve, cut) for wall/door integration.
- **dependency-fp04-r05**: Highlights that `cut_openings` depends on `room_boundaries` and `door_positions`, which are likely provided via starting stock.

## Execution Checklist
1. **Inspect Inventory**: Use `inspect` to confirm availability of `wall_solids` and other required outputs.
2. **Extrude Walls (if needed)**: Run `extrude_walls` if `wall_solids` is not in the starting stock.
3. **Cut Openings**: Execute `cut_openings` with `wall_solids` as input to produce `walls_with_openings`.
4. **Publish**: Use `publish` only when `walls_with_openings` and all other required artifacts are confirmed in the inventory.

## Cautions
- **Single-Use Processing**: Do not repeat `extrude_walls` or `cut_openings` once completed.
- **Inventory Dependency**: Ensure `wall_solids` is available before running `cut_openings`.
- **Publication Requirements**: `publish` is valid only when all required outputs (e.g., `door_positions`, `room_boundaries`) are confirmed in the inventory.
- **Starting Stock Limits**: Do not assume missing outputs from starting stock; verify via `inspect`.

Current observations and environment feedback always override this skill.