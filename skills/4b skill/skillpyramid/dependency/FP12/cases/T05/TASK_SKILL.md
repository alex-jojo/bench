# Cut Walls with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls_with_openings by extruding walls from available wall_axes and cutting scheduled openings in the resulting wall_solids.

## Possible Strategies
1. Use `extrude_walls` to generate wall_solids from available wall_axes.
2. Apply `cut_openings` to the resulting wall_solids to create walls_with_openings.
3. Verify that `walls_with_openings` is in the confirmed inventory before publishing.

## Retrieved Lessons
- **extrude_walls**: Required to generate wall_solids when missing from the inventory.
- **cut_openings**: Must follow extrude_walls to create walls_with_openings.
- **wall_axes**: Available in starting_stock, so no calibration is needed.
- **split_axes**: Not required for this task as wall_axes are sufficient.

## Execution Checklist
1. **Check inventory**: Confirm `wall_axes` are available (they are in starting_stock).
2. **Extrude walls**: If `wall_solids` are missing, call `extrude_walls` to generate them.
3. **Cut openings**: Apply `cut_openings` to the resulting `wall_solids` to produce `walls_with_openings`.
4. **Publish**: Only after `walls_with_openings` is confirmed in the inventory.

## Cautions
- Ensure `wall_axes` are available before extruding walls.
- Do not repeat `extrude_walls` or `cut_openings` once executed.
- Verify that `walls_with_openings` is present in the confirmed inventory before using `publish`.
- Starting_stock includes `assembled_plan` and `metric_mosaic`, but they are not required for this task.
- If `wall_solids` are already present, skip `extrude_walls` to save work units.