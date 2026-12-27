# Complete Floor-Wall Model with Doors

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Complete a floor and wall model by integrating scheduled door openings using existing outputs and required processing steps.

## Possible Strategies
1. Verify available outputs include `assembled_plan`, `door_positions`, and `metric_mosaic`.
2. Process missing outputs (`floor_slabs`, `wall_solids`, `walls_with_openings`).
3. Integrate `door_positions` into `wall_solids` via `cut_openings`.
4. Stitch sheets and calibrate mosaic for final model.

## Retrieved Lessons
- **sequential-wall-door-processing**: Ensure steps are executed in order (extrude walls → trace rooms → resolve door positions → cut openings).
- **dependency-fp04-r04**: Confirm all required artifacts are in inventory before publishing.
- **sequential-wall-door-modeling**: Use starting_stock artifacts to validate inputs and process missing outputs.

## Execution Checklist
1. **Inspect Inventory**: Confirm `assembled_plan`, `door_positions`, and `metric_mosaic` are available.
2. **Build Floor Slabs**: If `floor_slabs` is missing, execute `build_floor_slabs`.
3. **Extrude Walls**: Use `extrude_walls` to generate `wall_solids` from `wall_axes` and `wall_footprints`.
4. **Resolve Door Positions**: Ensure `door_positions` align with `wall_axes` before cutting.
5. **Cut Openings**: Execute `cut_openings` to modify `wall_solids` with `door_positions`, producing `walls_with_openings`.
6. **Calibrate Mosaic**: Run `calibrate_mosaic` to finalize alignment.
7. **Publish**: Confirm all artifacts (`floor_slabs`, `wall_solids`, `walls_with_openings`, `assembled_plan`, `metric_mosaic`) are in inventory.

## Cautions
- Avoid repeating completed processing (e.g., `extrude_walls` or `cut_openings`).
- Ensure `door_positions` are correctly aligned with `wall_axes` before cutting.
- If `publish` fails, recheck `calibrate_mosaic` or `stitch_sheets` for alignment issues.
- Use `inspect` to verify inventory state before each step.

Current observations and environment feedback always override this skill.