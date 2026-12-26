# Complete Model Assembly Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct a complete architectural model with calibrated walls, floor slabs, and door openings using existing plan data and calibration outputs.

## Possible Strategies
1. **Verify Inputs**: Confirm `room_boundaries`, `wall_network`, and `door_positions` are in starting_stock.
2. **Build Floor Slabs**: Use `build_floor_slabs` with `room_boundaries` to generate `floor_slabs`.
3. **Extrude Walls**: Apply `extrude_walls` to `wall_network` to create `wall_solids`.
4. **Cut Openings**: Execute `cut_openings` with `wall_solids` and `door_positions` to produce `walls_with_openings`.
5. **Calibrate Assembled Plan**: Use `calibrate_mosaic` on `assembled_plan` to generate `metric_mosaic`.
6. **Publish**: Finalize with `publish` when all components (`floor_slabs`, `walls_with_openings`, `metric_mosaic`) are available.

## Retrieved Lessons
- **Wall Openings Workflow**: Use `extrude_walls`, `resolve_door_positions`, and `cut_openings` sequence from `wall-openings-workflow` (already validated in dependency-fp09-r09).
- **Floor Slab Construction**: Mandatory step using `build_floor_slabs` with `room_boundaries` (from dependency-fp09-r03).
- **Calibration**: Ensure `metric_mosaic` is generated via `calibrate_mosaic` for final model alignment.

## Execution Checklist
- **Check Starting Stock**: Confirm `room_boundaries`, `wall_network`, `door_positions`, and `assembled_plan` are present.
- **Build Floor Slabs**: Execute `build_floor_slabs` using `room_boundaries` → produces `floor_slabs`.
- **Extrude Walls**: Run `extrude_walls` on `wall_network` → generates `wall_solids`.
- **Cut Openings**: Apply `cut_openings` with `wall_solids` and `door_positions` → creates `walls_with_openings`.
- **Calibrate Plan**: Use `calibrate_mosaic` on `assembled_plan` → produces `metric_mosaic`.
- **Publish Model**: Call `publish` when `floor_slabs`, `walls_with_openings`, and `metric_mosaic` are in inventory.

## Cautions
- **No Repeats**: Avoid repeating steps like `resolve_door_positions` if `door_positions` is already present.
- **Order Sensitivity**: Extrude walls before cutting openings; calibrate plan before finalizing.
- **Resource Limits**: Monitor work units (12 available) for multi-step processing.
- **Dependency Checks**: Ensure `assembled_plan` is calibrated for metric alignment.

Current observations and environment feedback always override this skill.