# Cut Openings for Walls

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Cut scheduled openings in walls to generate the required output `walls_with_openings`.

## Possible Strategies
1. Use `extrude_walls` to generate `wall_solids` from available `wall_axes`.
2. Apply `cut_openings` to the resulting `wall_solids` to create `walls_with_openings`.
3. Confirm `walls_with_openings` is in the inventory before publishing.

## Retrieved Lessons
- Use `extrude_walls` and `cut_openings` as they are directly related to the required output.
- Ensure prerequisite outputs (e.g., `wall_axes`) are available before starting processing.

## Execution Checklist
- Confirm `wall_axes` is in the available inventory.
- Run `extrude_walls` to generate `wall_solids`.
- Run `cut_openings` on `wall_solids` to produce `walls_with_openings`.
- Verify `walls_with_openings` is confirmed in the inventory.
- Use `publish` to finalize the deliverable.

## Cautions
- Do not repeat already completed processing steps (e.g., `extrude_walls`).
- Ensure spatial consistency between all steps.
- Only execute `cut_openings` if `wall_solids` are available.
- Always check the inventory before proceeding to avoid invalid actions.