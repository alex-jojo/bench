# Cut Walls with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls_with_openings by extruding walls from existing wall_axes and split_axes, then cutting scheduled openings in the resulting wall solids.

## Possible Strategies
1. **Confirm wall_solids availability**: If not present, extrude walls using wall_axes and split_axes.
2. **Cut openings**: Apply cut_openings to the resulting wall_solids to create walls_with_openings.
3. **Publish**: Finalize the deliverable only when walls_with_openings are confirmed in the inventory.

## Retrieved Lessons
- **Extrude walls**: Use `extrude_walls` to generate wall_solids from wall_axes and split_axes if not already available.
- **Cut openings**: Use `cut_openings` to process wall_solids into walls_with_openings.
- **Leverage starting stock**: Split_axes and wall_axes are pre-available, reducing the need for redundant processing.

## Execution Checklist
1. **Inspect inventory**: Verify if `wall_solids` are present. If not:
   - Run `extrude_walls` using `wall_axes` and `split_axes` from the starting stock.
2. **Cut scheduled openings**:
   - Execute `cut_openings` on the resulting `wall_solids` to produce `walls_with_openings`.
3. **Publish deliverable**:
   - Use `publish` only after confirming `walls_with_openings` is in the confirmed inventory.

## Cautions
- **Dependency on wall_solids**: Ensure `wall_solids` are available before cutting openings; otherwise, extrude walls first.
- **Avoid redundant steps**: Do not re-run `extrude_walls` or `cut_openings` if they’ve already been completed.
- **Resource constraints**: Use work units efficiently, as remaining calls and units are limited.
- **Inventory validation**: Always verify outputs in the confirmed inventory before publishing.

Current observations and environment feedback always override this skill.