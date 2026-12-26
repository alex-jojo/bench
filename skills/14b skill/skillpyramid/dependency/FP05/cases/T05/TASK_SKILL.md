# Wall Model with Scheduled Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `walls_with_openings` by extruding walls into solids and cutting scheduled openings, requiring a validated wall network.

## Possible Strategies
Construct wall network from axes data, extrude to solids, resolve door positions, then cut openings in sequence.

## Retrieved Lessons
- **dependency-fp05-r04**: Requires extrude_walls and cut_openings after wall network construction
- **wall-network-construction**: Connects endpoints and resolves intersections

## Execution Checklist
1. Confirm `split_axes` is available (present in starting_stock)
2. If `wall_network` is not in inventory, execute `weld_endpoints` on `split_axes` to create connected wall framework
3. Generate full-height wall solids using `extrude_walls` (requires `wall_network`) → produces `wall_solids`
4. Locate scheduled openings in model coordinates using `resolve_door_positions` → produces `door_positions`
5. Cut openings in wall solids using `cut_openings` (requires `wall_solids` and `door_positions`) → produces `walls_with_openings`
6. Verify `walls_with_openings` is present in available_outputs
7. Use `publish` when all required artifacts are confirmed

## Cautions
- Processing operations are single-use and irreversible
- Must verify all inputs are available before executing steps
- Cannot repeat operations already in starting_stock
- Must follow dependency order: network → extrusion → positioning → cutting
- `wall_network` must be validated before downstream operations

Current observations and environment feedback always override this skill.