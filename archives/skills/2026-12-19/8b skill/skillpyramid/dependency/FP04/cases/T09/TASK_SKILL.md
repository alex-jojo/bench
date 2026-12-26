# Complete Floor-Plan Model

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate a complete architectural model with calibrated floors, walls, and door openings from an assembled plan and source sheets.

## Possible Strategies
1. Confirm starting_stock contains assembled_plan and source_sheets
2. Build floor slabs from plan data
3. Extrude walls to create 3D solids
4. Resolve door positions in model coordinates
5. Cut openings in wall solids
6. Calibrate assembled drawing for metric accuracy
7. Verify all required outputs are available

## Retrieved Lessons
- Use extrude_walls → resolve_door_positions → cut_openings sequence from resolve-door-positions-cut-openings-workflow
- Require calibration of source sheets with calibrate_mosaic
- Validate all intermediate outputs before proceeding

## Execution Checklist
- Confirm assembled_plan and source_sheets are in available_outputs
- Execute build_floor_slabs to create floor_slabs
- Run build_wall_footprints to generate wall_footprints
- Apply extrude_walls to wall_footprints for wall_solids
- Use resolve_door_positions with wall_solids and assembled_plan for door_positions
- Apply cut_openings to wall_solids using door_positions for walls_with_openings
- Calibrate assembled_plan with calibrate_mosaic for metric_mosaic
- Verify all required outputs (floor_slabs, walls_with_openings, metric_mosaic) are present
- Use publish to export complete_model when all artifacts are confirmed

## Cautions
- Requires starting_stock with assembled_plan and source_sheets
- Depends on correct calibration of source sheets
- Must verify all intermediate outputs before proceeding
- Cannot omit calibration steps for metric accuracy
- Processing operations are single-use and cannot be repeated

Current observations and environment feedback always override this skill.