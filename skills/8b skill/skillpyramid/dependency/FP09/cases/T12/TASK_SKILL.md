# Complete Model Assembly Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with calibrated walls, floors, and door openings by integrating existing wall network data, door positions, and metric calibrations.

## Possible Strategies
1. Verify wall network integrity and door position accuracy using existing `wall_network` and `door_positions`
2. Generate floor slabs from room boundaries using `build_floor_slabs`
3. Extrude wall footprints into full-height solids with `extrude_walls`
4. Apply door openings to wall solids using `cut_openings`
5. Ensure all components meet metric calibration standards through `calibrate_mosaic`

## Retrieved Lessons
- **Wall Network Calibration**: Use `wall-network-calibration-and-construction` to ensure proper fragment registration and geometric processing
- **Ordered Extrusion**: `build_wall_footprints` → `extrude_walls` → `cut_openings` for proper wall solid creation and opening application
- **Metric Calibration**: `calibrate_mosaic` is required for final metric alignment of the complete model

## Execution Checklist
1. **Verify Wall Network**: Confirm `wall_network` is present (from starting_stock)
2. **Build Floor Slabs**: Execute `build_floor_slabs` to create room floor surfaces
3. **Extrude Walls**: Run `extrude_walls` to generate full-height wall solids (`wall_solids`)
4. **Cut Openings**: Apply `cut_openings` using `door_positions` and `wall_solids` to produce `walls_with_openings`
5. **Calibrate Mosaic**: Use `calibrate_mosaic` to align all components metrically
6. **Final Submission**: When all required outputs (`floor_slabs`, `wall_solids`, `walls_with_openings`, `metric_mosaic`) are present, use `publish` to export the complete_model

## Cautions
- Ensure all prerequisites are met before each step (e.g., wall_solids required for cut_openings)
- Monitor work units (12 available) to optimize processing order
- Do not skip metric calibration steps as they are critical for final output validity
- If any output is missing, the submission will fail - address missing components before final step