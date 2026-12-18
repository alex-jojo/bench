# Complete Floor & Wall Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with calibrated floor slabs, full-height walls, and scheduled door openings using available tools and starting_stock.

## Possible Strategies
1. Assemble plan fragments into a unified metric mosaic
2. Construct floor slabs and wall solids from footprints
3. Resolve door positions in model coordinates
4. Cut openings in wall solids using resolved door positions
5. Validate all required outputs before final submission

## Retrieved Lessons
- **resolve-door-positions-cut-openings-workflow**: Must execute extrude_walls → resolve_door_positions → cut_openings sequence with wall_solids as prerequisite
- **Calibration dependency**: Requires assembled_plan (from stitch_sheets) and metric_mosaic (from calibrate_mosaic) for accurate door positioning

## Execution Checklist
- [ ] Confirm starting_stock contains source_sheets and split_axes
- [ ] Use stitch_sheets to create assembled_plan from source_sheets
- [ ] Calibrate assembled_plan with calibrate_mosaic
- [ ] Build wall_footprints using build_wall_footprints
- [ ] Extrude wall_footprints to wall_solids via extrude_walls
- [ ] Resolve door positions in wall_solids using resolve_door_positions and assembled_plan
- [ ] Cut openings in wall_solids with cut_openings and door_positions
- [ ] Inspect available_outputs to confirm floor_slabs, wall_solids, and walls_with_openings
- [ ] Verify all required outputs are present before submitting

## Cautions
- Cannot omit wall_footprints or split_axes - these void the candidate
- Must execute extrude_walls before resolve_door_positions
- Cannot repeat completed processing operations
- Requires 12 work units for full execution
- Submission requires all components (floors, walls, door openings) in inventory

Current observations and environment feedback always override this skill.