# Floor Plan Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural floor plan model with integrated rooms, walls, floor slabs, and door openings using existing outputs and required tools.

## Possible Strategies
1. Leverage existing wall_network and split_axes for wall processing.
2. Use room_boundaries to build floor slabs.
3. Extrude walls to create full-height solids.
4. Apply door positions to walls to create openings.
5. Validate all required outputs before publishing.

## Retrieved Lessons
- Use `build_floor_slabs` to generate floor_slabs from room_boundaries.
- Use `extrude_walls` to create wall_solids from wall_network.
- Use `cut_openings` to apply door_positions to wall_solids, generating walls_with_openings.
- Ensure `publish` is executed only when all required artifacts (floor_slabs, walls_with_openings, assembled_plan) are confirmed.

## Execution Checklist
1. **Confirm available outputs**: Check that `assembled_plan`, `door_positions`, `room_boundaries`, `split_axes`, `wall_network`, and `wall_footprints` are present.
2. **Build floor slabs**: Run `build_floor_slabs` to generate `floor_slabs` from `room_boundaries`.
3. **Extrude walls**: Run `extrude_walls` to generate `wall_solids` from `wall_network`.
4. **Resolve door positions**: If `door_positions` are not already present, run `resolve_door_positions` (though they are in starting stock).
5. **Cut openings**: Run `cut_openings` to apply `door_positions` to `wall_solids`, generating `walls_with_openings`.
6. **Publish model**: Execute `publish` only when `floor_slabs`, `walls_with_openings`, and `assembled_plan` are confirmed in the inventory.

## Cautions
- Avoid reprocessing completed operations (e.g., `extrude_walls` or `build_floor_slabs`).
- Ensure `cut_openings` is applied after `extrude_walls` to use existing `wall_solids`.
- Verify that `publish` is executed only when all required artifacts are confirmed.
- Do not use untested tools like `stitch_sheets` or `calibrate_mosaic` unless necessary.