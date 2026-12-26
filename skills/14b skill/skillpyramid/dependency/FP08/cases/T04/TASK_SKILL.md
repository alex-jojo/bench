# Wall Model with Openings Construction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls with scheduled openings by reusing precomputed wall networks and room boundaries

## Possible Strategies
1. Use pre-existing wall network to build wall footprints
2. Extrude walls to full height
3. Resolve door positions in model coordinates
4. Cut openings in wall solids
5. Finalize with publication when all outputs are confirmed

## Retrieved Lessons
- dependency-fp08-r14: Resolve door positions before cutting wall openings with prerequisite wall network processing
- dependency-fp08-r05: Wall Model Assembly with Openings (emphasizes ordered processing of network -> positions -> cuts)
- dependency-fp08-r16: Floor-Plan Completion Workflow with Reused Wall Network Generation (highlights reuse of existing network structures)

## Execution Checklist
1. Confirm wall_network is available in inventory
2. Execute `build_wall_footprints` to generate wall_footprints
3. Execute `extrude_walls` to produce wall_solids
4. Execute `resolve_door_positions` to locate openings in model coordinates
5. Execute `cut_openings` using wall_solids and door_positions to create walls_with_openings
6. Use `inspect` to verify all required outputs are confirmed
7. Execute `publish` when walls_with_openings is confirmed in inventory

## Cautions
- Ensure wall_solids is generated before attempting cuts
- Verify door_positions are resolved in the correct coordinate system
- Avoid repeating operations already present in starting_stock
- Do not skip wall_network validation before building footprints
- Confirm all intermediate outputs are confirmed before final publication

Current observations and environment feedback always override this skill.