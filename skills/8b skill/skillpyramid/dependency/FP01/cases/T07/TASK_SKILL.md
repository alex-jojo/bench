# Wall Openings Processing Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls with all scheduled openings cut by sequentially processing source sheets, calibrating fragments, extracting wall geometry, resolving door positions, extruding walls, and cutting openings.

## Possible Strategies
1. Calibrate the west fragment using `calibrate_west_sheet` (already in starting_stock)
2. Extract wall axes from source sheets using `extract_wall_axes`
3. Split axes at intersections using `split_intersections`
4. Weld endpoints into a network using `weld_endpoints`
5. Build wall footprints from the network using `build_wall_footprints`
6. Extrude walls to create solids using `extrude_walls`
7. Resolve door positions using `resolve_door_positions`
8. Cut openings in wall solids using `cut_openings`
9. Verify all required outputs are present before publishing

## Retrieved Lessons
- **Sequential Processing**: Must follow extract_wall_axes → split_intersections → weld_endpoints → build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings (from dependency-fp01-r14)
- **Extrusion Dependency**: `cut_openings` requires `wall_solids` from `extrude_walls` (from dependency-fp01-r11)
- **Door Positioning**: `resolve_door_positions` must precede `cut_openings` (from dependency-fp01-r04)
- **Modular Workflow**: Follow the structured sequence in modularized-floor-plan-assembly-schema while omitting non-essential steps (from modularized-floor-plan-assembly-schema)

## Execution Checklist
- [ ] Confirm `source_sheets` and `west_metric` are in starting_stock
- [ ] Execute `extract_wall_axes` to create wall axes
- [ ] Run `split_intersections` on wall axes
- [ ] Use `weld_endpoints` to form wall network
- [ ] Call `build_wall_footprints` from wall network
- [ ] Extrude walls to create `wall_solids` using `extrude_walls`
- [ ] Resolve door positions with `resolve_door_positions`
- [ ] Cut openings using `cut_openings` with door positions and wall solids
- [ ] Verify `walls_with_openings` is in available_outputs
- [ ] Use `publish` to submit final deliverable

## Cautions
- Do not skip `extrude_walls` as it is required for `cut_openings`
- Ensure `resolve_door_positions` is completed before cutting openings
- Avoid repeating steps - each tool is single-use
- Confirm all intermediate outputs (wall_network, wall_solids, door_positions) are present before final cutting
- Check remaining calls and work units before each operation

Current observations and environment feedback always override this skill.