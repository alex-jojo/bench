# Resolve Door Position Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates for a floor plan when starting stock contains calibrated fragments (east_metric, west_metric) and source sheets.

## Possible Strategies
1. Stitch source sheets into an assembled plan if not already available
2. Process wall axes through splitting intersections and welding endpoints to form a connected wall network
3. Build wall footprints and extrude walls to create solid geometry
4. Trace room boundaries to define spatial enclosures
5. Resolve door positions using wall network and room boundaries
6. Verify door_positions is present in available_outputs before publication

## Retrieved Lessons
- From model-assembly-coordination: Must verify inventory completeness before executing publish, ensuring all interdependent components are processed in correct sequence
- From dependency-fp07-r14: resolve_door_positions must precede cut_openings, and wall_solids must be available in starting_stock for this workflow

## Execution Checklist
1. Check if assembled_plan exists in available_outputs. If not, execute stitch_sheets to register fragments
2. Execute extract_wall_axes on assembled_plan to get wall_axes
3. Split intersections in wall_axes to create split_axes
4. Weld coincident endpoints to form wall_network
5. Build wall footprints using build_wall_footprints
6. Extrude walls to generate wall_solids
7. Trace room boundaries with trace_rooms to define spatial enclosures
8. Resolve door positions using resolve_door_positions
9. Confirm door_positions is present in available_outputs
10. Use publish only when door_positions is confirmed in inventory

## Cautions
- Avoid re-running completed processing steps as this voids the candidate
- Ensure wall_solids is available before resolving door positions
- Do not bypass trace_rooms if room boundaries are needed for accurate door positioning
- Publication requires explicit verification of door_positions in inventory

Current observations and environment feedback always override this skill.