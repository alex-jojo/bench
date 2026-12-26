# Resolve Door Position Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates from source sheets as a standalone deliverable, ensuring all prerequisites are met before final submission.

## Possible Strategies
1. Calibrate source sheets into a unified plan if not already assembled
2. Construct wall network topology through axis extraction and welding
3. Execute door position resolution using model coordinate system
4. Verify output completeness before final submission

## Retrieved Lessons
- Building-complete-model-workflow: Emphasizes sequential phase ordering where wall network construction precedes door positioning
- Dependency-fp04-r19: Demonstrates that wall network prerequisites (split_axes, wall_network) must be available before resolving door positions
- Dependency-fp04-r13: Confirms resolve_door_positions is a mandatory pre-submission step that cannot be omitted

## Execution Checklist
1. [Check] Confirm starting_stock contains source_sheets (provided)
2. [If needed] Stitch source_sheets using stitch_sheets to create assembled_plan
3. [If needed] Calibrate assembled_plan using calibrate_mosaic
4. [If needed] Extract wall_axes using extract_wall_axes
5. [If needed] Split wall axes intersections using split_intersections
6. [If needed] Weld endpoints into wall_network using weld_endpoints
7. [Execute] Resolve door positions using resolve_door_positions (requires wall_network)
8. [Verify] Confirm door_positions in available_outputs
9. [Submit] Use publish tool when door_positions is confirmed

## Cautions
- Wall network must be fully constructed before resolving door positions
- Repeating processing steps will permanently void the work order
- Calibration steps may be skipped if assembled_plan is already in starting_stock
- Always verify door_positions is in inventory before attempting submission
- Avoid assuming prior completion of wall_solids or room_boundaries unless explicitly confirmed

Current observations and environment feedback always override this skill.