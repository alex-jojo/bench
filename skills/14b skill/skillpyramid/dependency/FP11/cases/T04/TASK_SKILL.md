# Wall Model with Openings Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Architectural modeling to deliver walls with all scheduled openings cut (`walls_with_openings`)

## Possible Strategies
1. Use wall_network to generate wall_solids via extrusion
2. Resolve door positions from plan data
3. Cut openings in wall_solids to produce final output

## Retrieved Lessons
- From *floor-plan-model-assembly-workflow*: Wall-axis processing requires sequential dependencies (split_intersections → weld_endpoints → trace_rooms)
- From *dependency-fp11-r05*: Critical sequence for openings delivery is `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`
- From *dependency-fp11-r16*: Confirm `walls_with_openings` is present in inventory before publication

## Execution Checklist
1. Confirm wall_network is available in inventory (already present in starting_stock)
2. Execute `build_wall_footprints` if wall_footprints are missing (not in starting_stock)
3. Run `extrude_walls` to generate wall_solids (requires wall_footprints)
4. Execute `resolve_door_positions` to locate openings in model coordinates
5. Call `cut_openings` with wall_solids and door_positions to produce walls_with_openings
6. Use `inspect` to verify all required outputs are confirmed
7. Submit via `publish` when walls_with_openings is in inventory

## Cautions
- Avoid reusing extrude_walls if wall_solids already exist
- Ensure door_positions are resolved before cut_openings
- Verify wall_network integrity before extrusion
- Publication fails if walls_with_openings is missing from inventory
- Repeating operations voids the candidate

Current observations and environment feedback always override this skill.