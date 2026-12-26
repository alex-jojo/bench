# Wall Model with Openings Construction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Architectural modeling to deliver walls with all scheduled openings cut (`walls_with_openings`) using pre-calibrated plan data and shared processing pipelines.

## Possible Strategies
1. Reuse the wall-network-and-room-boundary-processing-pipeline to generate wall_footprints from existing wall_axes and assembled_plan
2. Extrude walls into solids using wall_footprints
3. Resolve door positions using model coordinates
4. Cut openings in wall solids to produce final deliverable
5. Publish when required output is confirmed

## Retrieved Lessons
- **wall-network-and-room-boundary-processing-pipeline**: Standardized sequence to process wall axes into room boundaries and generate wall_footprints (required for extrusion)
- **dependency-fp07-r06**: Confirmed sequence `extrude_walls` → `resolve_door_positions` → `cut_openings` for opening placement
- **dependency-fp07-r10**: Requires room boundaries before floor slabs, but this task focuses on wall outputs only

## Execution Checklist
1. Confirm wall_axes and assembled_plan are available in starting_stock
2. Execute wall-network-and-room-boundary-processing-pipeline to produce wall_footprints (if not already in starting_stock)
3. Run `extrude_walls` using wall_footprints to generate wall_solids
4. Execute `resolve_door_positions` to locate openings in model coordinates
5. Run `cut_openings` with wall_solids to produce walls_with_openings
6. Verify walls_with_openings is in confirmed inventory
7. Use `publish` to submit deliverable when all requirements are satisfied

## Cautions
- Cannot repeat operations already in starting_stock (e.g., split_intersections)
- Must ensure wall_footprints is generated before extrusion
- Opening positions must be resolved before cutting
- Work units are limited to 12, requiring efficient operation sequence
- Do not bypass pipeline steps that generate required intermediates

Current observations and environment feedback always override this skill.