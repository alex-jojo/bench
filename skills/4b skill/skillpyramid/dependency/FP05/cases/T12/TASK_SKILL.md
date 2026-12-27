# Complete Floor and Wall Model

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate a complete architectural model with floor slabs, walls, and scheduled door openings using existing outputs and required processing steps.

## Possible Strategies
1. **Calibrate the assembled drawing** to produce `metric_mosaic` (required for final publication).
2. **Extrude wall footprints** to create full-height wall solids.
3. **Cut scheduled openings** in walls to produce walls with door openings.
4. **Build floor slabs** using room boundaries.
5. **Publish** the final model once all required artifacts are confirmed.

## Retrieved Lessons
- **model-construction-pipeline**: Sequential calibration, assembly, and processing are critical for model validation.
- **dependency-fp05-r03**: `calibrate_mosaic` is required for publication, even if fragments are already calibrated.
- **dependency-fp05-r09**: Door positioning and wall cutting are essential for final model completeness.
- **dependency-fp05-r16**: Wall network and room boundaries are foundational for floor slab generation.

## Execution Checklist
1. **Check inventory**: Confirm `assembled_plan`, `door_positions`, `room_boundaries`, and `wall_footprints` are available.
2. **Calibrate assembled plan**: Run `calibrate_mosaic` to generate `metric_mosaic` (required for publication).
3. **Extrude walls**: Use `extrude_walls` on `wall_footprints` to create `wall_solids`.
4. **Cut openings**: Apply `cut_openings` to `wall_solids` to produce `walls_with_openings`.
5. **Build floor slabs**: Use `build_floor_slabs` with `room_boundaries` to generate `floor_slabs`.
6. **Publish**: Execute `publish` only when `floor_slabs`, `walls_with_openings`, and `metric_mosaic` are confirmed in the inventory.

## Cautions
- **No redundant processing**: Avoid re-running steps already completed (e.g., `calibrate_east_sheet` or `calibrate_west_sheet`).
- **Missing `metric_mosaic`**: Final publication is invalid without this output, even if other artifacts are present.
- **Order dependency**: Ensure `calibrate_mosaic` is completed before wall and floor slab processing.
- **Resource limits**: Track work units carefully (each processing step costs 1 unit).

Current observations and environment feedback always override this skill.