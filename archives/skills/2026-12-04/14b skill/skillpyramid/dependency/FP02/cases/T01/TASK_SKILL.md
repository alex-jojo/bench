# Complete Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate a complete floor-plan model with room floors and walls containing all scheduled door openings by executing a structured sequence of operations.

## Possible Strategies
1. Construct wall footprints and derive wall network geometry
2. Resolve door positions in model coordinates
3. Execute atomic sequence to extrude walls and cut openings
4. Trace room boundaries for floor slab generation
5. Verify inventory completeness before final submission

## Retrieved Lessons
- **extrude-walls-cut-openings-sequence**: Atomic sequence for extruding walls and cutting openings (requires wall_network and door_positions)
- **dependency-fp02-r16**: Workflow to generate floor slabs and walls_with_openings for complete_model delivery
- **dependency-fp02-r04**: Inventory verification before submission (requires floor_slabs and walls_with_openings)

## Execution Checklist
1. [build_wall_footprints] - Construct wall footprints from room boundaries
2. [extract_wall_axes] - Extract wall axes across the plan
3. [split_intersections] - Split axes at crossings and junctions
4. [weld_endpoints] - Join coincident endpoints into a wall network
5. [resolve_door_positions] - Locate scheduled openings in model coordinates
6. [reuse skill: extrude-walls-cut-openings-sequence] - Generate walls_with_openings (requires wall_network and door_positions)
7. [trace_rooms] - Identify enclosed rooms and their boundaries
8. [build_floor_slabs] - Construct room floor slabs using room boundaries
9. [inspect] - Confirm inventory contains floor_slabs and walls_with_openings
10. [publish] - Export complete_model when all required outputs are confirmed

## Cautions
- Avoid repeating completed operations (single-use constraint)
- Ensure door positions are resolved before cutting openings
- Verify inventory completeness before final submission
- Cannot reuse wall_solids from prior processing
- Requires sufficient work units (12 available) to complete all operations

Current observations and environment feedback always override this skill.