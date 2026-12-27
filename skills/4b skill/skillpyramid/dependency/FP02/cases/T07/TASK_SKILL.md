# Cut Walls with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Perform structural modification to cut scheduled openings in wall solids, producing the required output `walls_with_openings`.

## Possible Strategies
1. **Check Inventory**: Verify if `wall_solids` are available from the starting stock or previous steps.
2. **Generate Wall Solids**: If `wall_solids` are not present, use `extrude_walls` to create them.
3. **Cut Openings**: Apply `cut_openings` to the wall solids to generate `walls_with_openings`.
4. **Publish**: Submit the final output only when `walls_with_openings` is confirmed in the inventory.

## Retrieved Lessons
- **Use `extrude_walls`** to generate `wall_solids` if not already available.
- **`cut_openings`** directly produces the required output `walls_with_openings`.
- **Avoid redundant processing** to conserve work units and calls.

## Execution Checklist
1. **Inspect Inventory**: Use `inspect` to confirm availability of `wall_solids`.
2. **Generate Wall Solids**: If `wall_solids` are missing, execute `extrude_walls`.
3. **Cut Openings**: Run `cut_openings` on the resulting `wall_solids`.
4. **Publish**: Use `publish` only after `walls_with_openings` is confirmed in the inventory.

## Cautions
- **Do not repeat processing** for already completed steps (e.g., `extrude_walls` if `wall_solids` are already in inventory).
- **Ensure `wall_solids` are available** before applying `cut_openings`.
- **Conserve work units** by avoiding unnecessary steps. Each processing operation costs one work unit.
- **Check inventory status** after each step to avoid invalid actions.

Current observations and environment feedback always override this skill.