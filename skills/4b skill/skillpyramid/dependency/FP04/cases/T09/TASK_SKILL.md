# Complete Floor and Wall Model with Doors

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct a complete architectural model of rooms, walls, and scheduled door openings using sequential spatial decomposition and iterative refinement.

## Possible Strategies
1. **Start with existing assembled plan** from starting_stock.
2. **Build floor slabs** to establish room boundaries.
3. **Generate full-height wall solids** to define wall structures.
4. **Resolve door positions** in model coordinates.
5. **Cut openings** in walls to accommodate door placements.
6. **Calibrate the assembled drawing** to ensure alignment.
7. **Publish the complete model** when all required artifacts are confirmed.

## Retrieved Lessons
- **comprehensive-floor-plan-modeling**: Sequential decomposition of spatial elements (walls, rooms, openings) ensures dependencies are respected.
- **dependency-fp04-r12**: Integration of room boundaries and wall networks through `trace_rooms` and `extrude_walls`.
- **dependency-fp04-r05**: Door positioning within model coordinates using `resolve_door_positions` before modifying walls.

## Execution Checklist
- **build_floor_slabs**: Confirm `floor_slabs` is produced to establish room boundaries.
- **extrude_walls**: Ensure `wall_solids` is generated to define wall structures.
- **resolve_door_positions**: Locate door openings in model coordinates to prepare for wall modifications.
- **cut_openings**: Modify walls to include scheduled door openings, producing `walls_with_openings`.
- **calibrate_mosaic**: Align the assembled drawing with calibration tools to ensure accuracy.
- **publish**: Submit the complete model only when `floor_slabs`, `walls_with_openings`, and `metric_mosaic` are confirmed in the inventory.

## Cautions
- Avoid redundant calibrations (e.g., `calibrate_east_sheet` or `calibrate_west_sheet` if `assembled_plan` is already in starting_stock).
- Ensure door positions (`door_positions`) align with wall solids (`wall_solids`) to prevent structural inconsistencies.
- Monitor work units to avoid exceeding resource limits during calibration and wall modification steps.
- If `calibrate_mosaic` is skipped, verify that `assembled_plan` from starting_stock is sufficient for final submission.