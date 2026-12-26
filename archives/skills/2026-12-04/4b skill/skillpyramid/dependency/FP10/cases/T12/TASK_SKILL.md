# Complete Floor-Wall Model

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Complete a floor-plan model by integrating room floors, walls, and scheduled door openings using available outputs and required processing.

## Possible Strategies
1. **Verify Existing Outputs**: Check if `assembled_plan`, `door_positions`, and `metric_mosaic` are already in the inventory (starting_stock).
2. **Build Floor Slabs**: Use `build_floor_slabs` if `floor_slabs` are not present.
3. **Build Wall Footprints**: Use `build_wall_footprints` if `wall_footprints` are not present (already in starting_stock).
4. **Extrude Walls**: Use `extrude_walls` to generate `wall_solids` if not already present.
5. **Resolve Door Positions**: Use `resolve_door_positions` to ensure `door_positions` are correctly aligned.
6. **Calibrate Mosaic**: Use `calibrate_mosaic` if `metric_mosaic` is not in the inventory (already present).
7. **Publish**: Execute `publish` once all required artifacts (`floor_slabs`, `wall_solids`, `walls_with_openings`, `complete_model`) are confirmed in the inventory.

## Retrieved Lessons
- **dependency-fp10-r14**: Use `assembled_plan` as a foundation for wall and floor alignment.
- **dependency-fp10-r12**: Align `door_positions` with `split_axes` and `wall_axes` for accurate openings.
- **dependency-fp10-r01**: Calibrate `metric_mosaic` when necessary, but skip if already present.

## Execution Checklist
1. **Inspect Inventory**: Confirm `assembled_plan`, `door_positions`, and `metric_mosaic` are in the confirmed inventory.
2. **Build Floor Slabs**: If `floor_slabs` are missing, call `build_floor_slabs`.
3. **Extrude Walls**: If `wall_solids` are missing, call `extrude_walls`.
4. **Resolve Door Positions**: If `door_positions` are missing, call `resolve_door_positions`.
5. **Check Calibration**: If `metric_mosaic` is missing, call `calibrate_mosaic`.
6. **Publish**: Once all artifacts are confirmed, call `publish`.

## Cautions
- **Avoid Repeating Processing**: Do not re-run `build_wall_footprints` or `calibrate_mosaic` if outputs are already present.
- **Check Work Units**: Ensure sufficient `work_units` before executing costly operations.
- **Use Inspection**: Verify inventory state before proceeding to avoid voiding the candidate.
- **Final Submission**: Only call `publish` when all required outputs (`complete_model`) are confirmed in the inventory.

Current observations and environment feedback always override this skill.