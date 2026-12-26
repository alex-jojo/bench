# Cut Wall Openings Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls_with_openings by sequentially extruding walls from wall_axes, resolving door positions, and cutting openings in the resulting wall solids.

## Possible Strategies
1. Use wall_axes from starting_stock to extrude walls into wall_solids.
2. Resolve door positions in model coordinates using door schedules.
3. Cut openings in the generated wall_solids to produce walls_with_openings.
4. Publish the final output when all required artifacts are confirmed.

## Retrieved Lessons
- **sequential-floor-plan-construction**: Wall extrusion must precede door positioning and opening cutting.
- **dependency-fp12-r19**: Validate that `extrude_walls`, `resolve_door_positions`, and `cut_openings` form a validated workflow.
- **dependency-fp12-r20**: Optimize resource use by reusing starting_stock outputs (e.g., wall_axes) instead of redundant tools.

## Execution Checklist
1. **Confirm wall_axes availability**: Starting_stock includes `wall_axes` for wall extrusion.
2. **Extrude walls**: Run `extrude_walls` to generate `wall_solids` (requires 1 work unit).
3. **Resolve door positions**: Use `resolve_door_positions` to locate openings (requires 1 work unit).
4. **Cut openings**: Apply `cut_openings` to `wall_solids` to produce `walls_with_openings` (requires 1 work unit).
5. **Publish**: Execute `publish` only when `walls_with_openings` is confirmed in the inventory.

## Cautions
- Avoid reusing already completed tools (e.g., `extrude_walls` cannot be repeated).
- Ensure `wall_solids` are generated before `cut_openings` to prevent missing inputs.
- Monitor work_units: Total cost (3 units) must not exceed available resources (12 units).
- If `walls_with_openings` is already in starting_stock, skip `extrude_walls` and `cut_openings`.

Current observations and environment feedback always override this skill.