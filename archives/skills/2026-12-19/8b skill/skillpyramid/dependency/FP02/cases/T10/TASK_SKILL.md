# Door Position Resolution Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates from source sheets through calibrated plan processing to meet the target deliverable.

## Possible Strategies
1. Assemble source sheets into a coordinated plan using `stitch_sheets` and `calibrate_mosaic`
2. Extract and split wall axes with `extract_wall_axes` and `split_intersections`
3. Extrude walls to create solids with `extrude_walls`
4. Resolve door positions from wall solids with `resolve_door_positions`
5. Validate output before submission

## Retrieved Lessons
- **dependency-fp02-r13**: `resolve_door_positions` requires `wall_solids` from `extrude_walls` and must precede `publish`
- **dependency-fp02-r10**: Door position resolution depends on split axes (`split_intersections`) for accurate coordinate mapping
- **dependency-fp02-r19**: `cut_openings` depends on resolved door positions, confirming their necessity as intermediate output

## Execution Checklist
1. Confirm `source_sheets` in inventory (starting stock)
2. Execute `stitch_sheets` to create `assembled_plan`
3. Run `calibrate_mosaic` for metric alignment
4. Use `extract_wall_axes` to get `wall_axes`
5. Apply `split_intersections` to produce `split_axes`
6. Call `extrude_walls` to generate `wall_solids`
7. Execute `resolve_door_positions` with `wall_solids` input
8. Verify `door_positions` exists in inventory
9. Use `publish` when all required outputs are confirmed

## Cautions
- Assumes source sheets are available in starting stock
- Requires calibrated plan for accurate coordinate mapping
- Must execute `resolve_door_positions` before submission
- Missing intermediate outputs (e.g., `wall_solids`) will invalidate the process
- Calibrate_mosaic is critical for metric alignment of door positions

Current observations and environment feedback always override this skill.