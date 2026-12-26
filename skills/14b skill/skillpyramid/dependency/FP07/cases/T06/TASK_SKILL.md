# Door Position Calibration Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates by calibrating drawing fragments and reusing a standardized wall-network/room-boundary pipeline for foundational geometry processing.

## Possible Strategies
1. Stitch east/west fragments into a unified plan
2. Process wall axes through shared pipeline to get room boundaries
3. Resolve door positions using calibrated model coordinates

## Retrieved Lessons
- dependency-fp07-r11: Requires assembled_plan and room_boundaries as prerequisites for resolve_door_positions
- dependency-fp07-r06: Confirms pipeline steps (split_intersections → weld_endpoints → build_wall_footprints → trace_rooms) must be completed before door positioning
- dependency-fp07-r10: Shows resolve_door_positions must precede cut_openings in wall processing sequences

## Execution Checklist
1. Confirm source_sheets, east_metric, and west_metric are in starting_stock
2. Execute stitch_sheets to create assembled_plan
3. Run extract_wall_axes to get wall_axes
4. Split axes at crossings with split_intersections
5. Join endpoints with weld_endpoints to create wall_network
6. Build wall footprints with build_wall_footprints
7. Trace rooms to get room_boundaries
8. Resolve door positions with resolve_door_positions
9. Verify door_positions is in inventory
10. Use publish to submit deliverable

## Cautions
- Cannot bypass pipeline steps (split_intersections → weld_endpoints → build_wall_footprints → trace_rooms)
- Must verify assembled_plan exists before resolving door positions
- Ensure no duplicate processing of already-calibrated fragments
- Monitor work_units to avoid exceeding resource limits (max 12 units available)

Current observations and environment feedback always override this skill.