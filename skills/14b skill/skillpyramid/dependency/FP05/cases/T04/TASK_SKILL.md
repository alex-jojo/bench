# Deliver Walls with Scheduled Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Wall model completion by generating `walls_with_openings` through extrusion and opening cuts, leveraging existing wall network.

## Possible Strategies
1. Use pre-existing `wall_network` from starting_stock
2. Generate `wall_solids` via `extrude_walls`
3. Resolve door positions with `resolve_door_positions`
4. Cut openings using `cut_openings`
5. Submit via `publish` when deliverable is complete

## Retrieved Lessons
- From dependency-fp05-r04: Must execute `extrude_walls` before `cut_openings`; wall network is already available in starting_stock
- From wall-network-construction: Wall network is already validated and present in starting_stock

## Execution Checklist
1. Confirm `wall_network` is present in starting_stock (already available)
2. Check if `wall_solids` exists in available_outputs:
   - If missing, execute `extrude_walls` (requires `wall_network`)
3. Check if `door_positions` exists in available_outputs:
   - If missing, execute `resolve_door_positions` (requires `wall_network`)
4. Execute `cut_openings` (requires both `wall_solids` and `door_positions`)
5. Verify `walls_with_openings` is present in available_outputs
6. Use `publish` to submit when deliverable is confirmed

## Cautions
- Do not attempt to regenerate `wall_network` - it's already present in starting_stock
- Ensure `wall_solids` is generated before attempting to cut openings
- Confirm `door_positions` is available before using `cut_openings`
- Publication should only occur when `walls_with_openings` is confirmed in inventory

Current observations and environment feedback always override this skill.