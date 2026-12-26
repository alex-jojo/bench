# Door Position Calibration Pipeline

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate model-coordinate door positions (door_positions) by calibrating drawing fragments, assembling a unified plan, and processing wall networks through a standardized pipeline.

## Possible Strategies
1. Stitch source_sheets into a unified assembled_plan
2. Calibrate east/west fragments for metric alignment
3. Process wall axes through shared pipeline to establish room boundaries
4. Resolve door positions using calibrated model coordinates

## Retrieved Lessons
- **dependency-fp07-r11**: Requires assembled_plan and room_boundaries as prerequisites for resolve_door_positions
- **dependency-fp07-r06**: Confirms pipeline intermediates (split_axes, wall_network) must be explicitly tracked
- **dependency-fp07-r14**: Validates that resolve_door_positions must follow wall_network completion

## Execution Checklist
1. **Inspect** available_outputs to confirm starting_stock contains source_sheets
2. **Stitch_sheets** to produce assembled_plan if missing
3. **Calibrate_east_sheet** and **calibrate_west_sheet** to produce east_metric/west_metric if missing
4. **Extract_wall_axes** to generate wall_axes
5. **Split_intersections** → **Weld_endpoints** → **Build_wall_footprints** → **Trace_rooms** to complete wall_network and produce room_boundaries
6. **Resolve_door_positions** to generate required door_positions output
7. **Publish** when door_positions is confirmed in inventory

## Cautions
- Never repeat processing steps already in starting_stock (e.g., pre-existing east_metric/west_metric)
- Verify room_boundaries are explicitly produced by the wall-network pipeline
- Monitor work_units to avoid exceeding resource limits (12 units available)
- Do not bypass pipeline steps (split_intersections → weld_endpoints → build_wall_footprints → trace_rooms)

Current observations and environment feedback always override this skill.