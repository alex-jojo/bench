# Wall Model with Scheduled Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `walls_with_openings` by cutting openings in wall solids, with prerequisite wall network and door position preparation.

## Possible Strategies
1. Extract wall axes from the assembled plan.
2. Process wall axes to create a network and resolve door positions.
3. Extrude walls into solids.
4. Cut openings in the wall solids.

## Retrieved Lessons
- **dependency-fp10-r02**: Wall network preparation is required before cutting openings.
- **dependency-fp10-r16**: Extrude walls before cutting openings to ensure structural integrity.
- **dependency-fp10-r19**: Reuse wall network preparation steps to avoid redundant work.

## Execution Checklist
1. **Extract Wall Axes**: Use `extract_wall_axes` on `assembled_plan` to generate `wall_axes`.
2. **Split Intersections**: Use `split_intersections` on `wall_axes` to produce `split_axes`.
3. **Weld Endpoints**: Use `weld_endpoints` on `split_axes` to create `wall_network`.
4. **Resolve Door Positions**: Use `resolve_door_positions` to generate `door_positions`.
5. **Extrude Walls**: Use `extrude_walls` on `wall_network` to produce `wall_solids`.
6. **Cut Openings**: Use `cut_openings` on `wall_solids` to generate `walls_with_openings`.
7. **Publish**: Use `publish` only when `walls_with_openings` is confirmed in inventory.

## Cautions
- Repeating completed operations voids the candidate. Ensure each step is executed only once.
- Wall network must be fully resolved before extrusion. Door position resolution is critical for accurate opening placement.
- Verify `walls_with_openings` is present in inventory before using `publish`.

Current observations and environment feedback always override this skill.