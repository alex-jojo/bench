# Wall Opening Fabrication (Shared Atomic Core)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Delegate wall-opening fabrication to a shared atomic operation encapsulating extrude_walls → resolve_door_positions → cut_openings. 

## Possible Strategies
1. Confirm assembled_plan and source_sheets are available from starting_stock
2. Generate wall_axes via extract_wall_axes on assembled_plan
3. Split intersections via split_intersections to create split_axes
4. Weld endpoints via weld_endpoints to form wall_network
5. Build wall footprints via build_wall_footprints using wall_network
6. Extrude walls via extrude_walls to generate wall_solids
7. Resolve door positions via resolve_door_positions using source_sheets
8. Cut openings via cut_openings to produce walls_with_openings
9. Verify output completeness before publishing

## Retrieved Lessons
- generate-walls-with-openings: Provides the core workflow pattern for walls_with_openings generation
- dependency-fp02-r17: Highlights the need to coordinate with starting_stock contents
- dependency-fp02-r19: Emphasizes the importance of proper input sequencing for openings

## Execution Checklist
1. [inspect] Confirm assembled_plan and source_sheets are available in inventory
2. [extract_wall_axes] Process assembled_plan to generate wall_axes
3. [split_intersections] Process wall_axes to create split_axes
4. [weld_endpoints] Process split_axes to form wall_network
5. [build_wall_footprints] Use wall_network to generate wall_footprints
6. [extrude_walls] Process wall_footprints to create wall_solids
7. [resolve_door_positions] Use source_sheets to locate door positions
8. [cut_openings] Apply door_positions to wall_solids to produce walls_with_openings
9. [inspect] Verify walls_with_openings is in confirmed inventory
10. [publish] Submit deliverable when all required outputs are confirmed

## Cautions
- Avoid repeating operations that produced listed outputs (e.g., re-running extrude_walls)
- Ensure door_positions are resolved before cutting openings
- Verify all required inputs (wall_solids, door_positions) are available before executing cut_openings
- If wall_network is missing, ensure split_intersections and weld_endpoints are executed first
- Starting_stock may require additional calibration steps if assembled_plan is incomplete

Current observations and environment feedback always override this skill.