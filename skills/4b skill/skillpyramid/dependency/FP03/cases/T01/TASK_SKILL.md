# Complete Floor-Wall Model with Doors

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct a complete architectural model with room floors, walls, and scheduled door openings by sequentially processing available outputs and resolving dependencies.

## Possible Strategies
1. **Build foundational elements**: Start with floor slabs and wall footprints to establish the base structure.
2. **Form wall network**: Extrude walls and weld endpoints to create a coherent wall network.
3. **Resolve door positions**: Align door openings with wall axes and split intersections.
4. **Cut openings**: Use resolved door positions to modify wall solids.
5. **Final calibration**: Stitch sheets and calibrate the assembled plan for final validation.
6. **Publish**: Confirm all required artifacts are in the inventory before exporting the complete model.

## Retrieved Lessons
- **Coordinate alignment**: Use `resolve-door-positions` to map door openings to wall structures (dependency-fp03-r18).
- **Artifact validation**: Ensure `assembled_plan` and `wall_solids` are available before cutting openings (dependency-fp03-r14).
- **Single-use constraints**: Avoid repeating completed operations (e.g., `extrude_walls` after `wall_solids` is already produced).

## Execution Checklist
1. **Check inventory**: Confirm `wall_axes` and `split_axes` are available for door positioning.
2. **Build floor slabs**: Use `build_floor_slabs` to generate `floor_slabs` (required for final model).
3. **Build wall footprints**: Use `build_wall_footprints` to create `wall_footprints`.
4. **Extrude walls**: Apply `extrude_walls` to generate `wall_solids`.
5. **Weld endpoints**: Use `weld_endpoints` to form `wall_network`.
6. **Resolve door positions**: Execute `resolve_door_positions` to produce `door_positions`.
7. **Cut openings**: Apply `cut_openings` to `wall_solids` using `door_positions` to create `walls_with_openings`.
8. **Stitch sheets**: Use `stitch_sheets` to assemble fragments into `assembled_plan` (if not already in starting stock).
9. **Calibrate mosaic**: Run `calibrate_mosaic` to finalize the assembled plan (if needed).
10. **Publish**: Submit `publish` only when all artifacts (`floor_slabs`, `wall_solids`, `walls_with_openings`, `assembled_plan`) are confirmed in the inventory.

## Cautions
- **Avoid redundant steps**: Do not re-extrude walls after `wall_solids` is already produced.
- **Door order**: Resolve door positions before cutting openings to ensure accurate placement.
- **Calibration**: Use `calibrate_mosaic` only if `assembled_plan` is not already in starting stock.
- **Inventory checks**: Verify all required outputs (e.g., `door_positions`, `walls_with_openings`) are present before publishing.
- **Resource limits**: Monitor work units and remaining calls to avoid exceeding constraints.