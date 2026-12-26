# Create Walls with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver walls with all scheduled openings cut by sequentially resolving door positions, extruding walls into solids, and cutting openings

## Possible Strategies
1. Use existing wall network to extrude full-height wall solids
2. Resolve door positions from assembled plan fragments
3. Cut openings in wall solids using resolved door positions

## Retrieved Lessons
- **dependency-fp08-r19**: Extrude walls before resolving door positions to ensure structural components exist for openings
- **dependency-fp08-r05**: Sequential processing requires wall network → wall solids → door positions → openings
- **dependency-fp08-r20**: Wall solids and door positions are prerequisites for cutting openings

## Execution Checklist
1. Confirm `wall_network` is available from starting stock
2. Execute `extrude_walls` to produce `wall_solids` (1 work unit)
3. Use `resolve_door_positions` to determine opening locations (1 work unit)
4. Run `cut_openings` with `wall_solids` and `door_positions` to create `walls_with_openings` (1 work unit)
5. Verify `walls_with_openings` is in inventory before using `publish` (0 work units)

## Cautions
- Requires `wall_network` in starting stock; missing wall network will block progress
- Must extrude walls before resolving door positions to maintain structural integrity
- Final publication requires `walls_with_openings` to be the only required output
Current observations and environment feedback always override this skill.