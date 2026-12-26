# Complete Floor-Plan Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with calibrated drawings, resolved door openings, and structured walls from east_metric and source_sheets.

## Possible Strategies
1. **Sequential Construction**: Build floor slabs, construct wall footprints, extrude walls into solids, resolve door positions, cut openings, stitch sheets, and calibrate the assembled plan.
2. **Dependency Validation**: Ensure all prerequisite outputs exist before each operation (e.g., wall_solids for door positioning).
3. **Calibration First**: Calibrate the assembled plan before final submission to meet metric alignment requirements.

## Retrieved Lessons
- **Floor Slabs as Precondition** (dependency-fp11-r02): `build_floor_slabs` must occur before wall processing to ensure structural integration.
- **Door Integration Dependency** (dependency-fp11-r10): `resolve_door_positions` requires wall_solids, and `cut_openings` depends on both wall_solids and door_positions.
- **Sequential Wall Processing** (dependency-fp11-r14): Wall footprints must be extruded into solids before door openings can be cut.

## Execution Checklist
- **Confirm Starting Stock**: Ensure `east_metric` and `source_sheets` are available.  
- **Build Floor Slabs**: Use `build_floor_slabs` to generate `floor_slabs` (required for complete_model).  
- **Construct Wall Footprints**: Run `build_wall_footprints` to create `wall_footprints` from source sheets.  
- **Extrude Walls**: Apply `extrude_walls` to produce `wall_solids` from `wall_footprints`.  
- **Resolve Door Positions**: Execute `resolve_door_positions` to determine opening coordinates (`door_positions`).  
- **Cut Openings**: Use `cut_openings` with `wall_solids` and `door_positions` to generate `walls_with_openings`.  
- **Stitch Sheets**: Run `stitch_sheets` to combine east and west fragments into `assembled_plan`.  
- **Calibrate Assembled Plan**: Apply `calibrate_mosaic` to produce `metric_mosaic` for metric alignment.  
- **Final Submission**: Use `publish` only when `floor_slabs`, `walls_with_openings`, `assembled_plan`, and `metric_mosaic` are in inventory.

## Cautions
- **No Repeats**: Do not re-execute completed steps (e.g., `build_floor_slabs` cannot be rerun).  
- **Prerequisite Checks**: Validate outputs like `wall_solids` before `cut_openings` to avoid invalid actions.  
- **Calibration First**: Always calibrate the assembled plan (`metric_mosaic`) before submission.  
- **Resource Limits**: Monitor remaining calls and work units to avoid exceeding the 14-call and 12-work-unit limits.  

Current observations and environment feedback always override this skill.