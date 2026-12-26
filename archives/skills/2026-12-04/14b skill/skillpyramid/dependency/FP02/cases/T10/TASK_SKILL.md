# Door Position Modeling Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Model-coordinate-resolution task to deliver `door_positions` from source_sheets through calibrated plan assembly and wall network derivation.

## Possible Strategies
Follow the calibrated plan assembly workflow: stitch source sheets → calibrate mosaic → extract and process wall axes → resolve door positions using the resulting wall network.

## Retrieved Lessons
- dependency-fp02-r01: Requires `assembled_plan` calibration before wall-axis processing
- dependency-fp02-r07: Wall network must be complete before resolving door positions
- dependency-fp02-r18: Shared sequence confirms wall network prerequisites for door resolution

## Execution Checklist
1. Confirm starting_stock contains source_sheets
2. [stitch_sheets] to create assembled_plan from source_sheets
3. [calibrate_mosaic] to produce metric_mosaic from assembled_plan
4. [extract_wall_axes] to derive wall_axes from metric_mosaic
5. [split_intersections] to process wall_axes into split_axes
6. [weld_endpoints] to generate wall_network from split_axes
7. [resolve_door_positions] to calculate door_positions using wall_network
8. [inspect] to verify door_positions is in confirmed inventory
9. [publish] when all required_output is confirmed

## Cautions
- Wall network must be fully resolved before calling resolve_door_positions
- Cannot reuse processing steps already in starting_stock
- Single-use operations void candidates if repeated
- Must complete all prerequisite processing before submission

Current observations and environment feedback always override this skill.