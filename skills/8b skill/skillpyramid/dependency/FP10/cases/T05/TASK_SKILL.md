# Cut Walls with Openings Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls_with_openings by extruding walls from footprints, resolving door positions using wall network integration, and cutting openings in wall solids.

## Possible Strategies
1. Extrude walls from footprints to create wall solids
2. Resolve door positions using wall network integration
3. Cut openings in wall solids using resolved door positions
4. Verify output is available before submission

## Retrieved Lessons
- **Extrude-and-Cut Sequence**: Requires wall_footprints and door_positions as prerequisites (from `extrude-and-cut`)
- **Wall Network Dependency**: Door position resolution depends on wall network integration (from `dependency-fp10-r01`)
- **Single-Use Constraints**: Cannot repeat processing operations or use missing inputs (from public instructions)

## Execution Checklist
1. **Verify Wall Footprints**: Confirm `wall_footprints` is available from starting stock or generate it via `build_wall_footprints` if missing
2. **Extrude Walls**: Execute `extrude_walls` to produce `wall_solids` from `wall_footprints`
3. **Resolve Door Positions**: Use `resolve_door_positions` with `wall_network` (derived from `split_axes`/`wall_axes`) to locate openings
4. **Cut Openings**: Apply `cut_openings` with `wall_solids` and `door_positions` to produce `walls_with_openings`
5. **Inspect Inventory**: Use `inspect` to confirm `walls_with_openings` appears in `available_outputs`
6. **Publish**: Execute `publish` when all required outputs are validated

## Cautions
- **Missing Inputs**: Requires `wall_footprints` (not in starting_stock) and `wall_network` (derived from `split_axes`/`wall_axes`)
- **Order Dependency**: `extrude_walls` must precede `cut_openings`; `resolve_door_positions` must complete before opening cuts
- **Single-Use Enforcement**: Repeating operations or using missing inputs will void the candidate
- **Metric Consistency**: Ensure `metric_mosaic` calibration is complete for accurate positioning

Current observations and environment feedback always override this skill.