# Door Position Calibration Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver `door_positions` by reusing a shared calibration-stitching workflow to map scheduled openings in model coordinates

## Possible Strategies
1. Calibrate drawing fragments (already done via east_metric/west_metric)
2. Stitch fragments into unified plan
3. Extract and process wall axes
4. Trace room boundaries
5. Resolve door positions using model coordinates

## Retrieved Lessons
- Calibration-stitching workflow (dependency-fp03-r06) confirms door position resolution depends on room boundaries derived from assembled plans
- Floor slabs and opened walls (dependency-fp03-r19) indicate model completeness requires validated room boundaries
- Wall model assembly (dependency-fp03-r05) confirms door resolution depends on wall network topology

## Execution Checklist
1. [Inspect] Confirm starting_stock contains source_sheets, east_metric, west_metric
2. [Stitch Sheets] Use stitch_sheets on source_sheets to create assembled_plan
3. [Extract Axes] Run extract_wall_axes on assembled_plan
4. [Split Intersections] Process split_intersections on wall_axes
5. [Weld Endpoints] Execute weld_endpoints on split_axes
6. [Trace Rooms] Use trace_rooms to generate room_boundaries
7. [Resolve Positions] Execute resolve_door_positions using room_boundaries
8. [Publish] Confirm door_positions in inventory then use publish

## Cautions
- Avoid re-calibrating east/west sheets as metrics are already validated
- Ensure assembled_plan is fully processed before tracing rooms
- Verify room_boundaries are complete before resolving door positions
- Do not reuse incomplete wall_network data for door resolution
- Always confirm door_positions in inventory before final submission

Current observations and environment feedback always override this skill.