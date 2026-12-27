# Cut Walls with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute the workflow to deliver walls with scheduled openings cut, leveraging existing outputs and required processing steps.

## Possible Strategies
1. **Generate Wall Solids**: Use `extrude_walls` to create full-height wall solids from available wall axes.
2. **Cut Openings**: Apply `cut_openings` to the resulting wall_solids to produce the final output `walls_with_openings`.

## Retrieved Lessons
- **extrude_walls**: Generates `wall_solids` from wall axes (requires `wall_axes` or `wall_network`).
- **cut_openings**: Produces `walls_with_openings` by modifying `wall_solids`.

## Execution Checklist
1. **Check Inventory**: Confirm `wall_axes` or `wall_network` are available (starting stock includes `wall_axes`).
2. **Extrude Walls**: Call `extrude_walls` to generate `wall_solids`.
3. **Cut Openings**: Call `cut_openings` on `wall_solids` to produce `walls_with_openings`.
4. **Validate Output**: Ensure `walls_with_openings` is in the confirmed inventory before publishing.

## Cautions
- Ensure `wall_solids` are available before applying `cut_openings`.
- Do not repeat processing steps already completed (e.g., `extrude_walls`).
- Verify all required inputs (e.g., `wall_axes`) are present in the inventory.
- Use `inspect` to confirm intermediate outputs before proceeding.

Current observations and environment feedback always override this skill.