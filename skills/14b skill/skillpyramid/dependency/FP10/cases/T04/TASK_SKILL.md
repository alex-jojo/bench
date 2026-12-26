# Wall Openings Preparation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `walls_with_openings` by cutting openings in wall solids, with prerequisite wall network and door position preparation.

## Possible Strategies
Leverage pre-assembled plan data and wall network to first resolve door positions, then extrude walls and cut openings in sequence.

## Retrieved Lessons
- **dependency-fp10-r02**: Emphasizes prerequisite wall network preparation before opening cuts
- **wall-network-and-door-position-preparation**: Highlights door position resolution as critical preprocessing
- **dependency-fp10-r19**: Suggests using assembled plan data for accurate opening placement

## Execution Checklist
1. Confirm `wall_network` exists in inventory (provided in starting_stock)
2. Execute `resolve_door_positions` to generate `door_positions` using `wall_network`
3. Execute `build_wall_footprints` to generate `wall_footprints` from `wall_network`
4. Execute `extrude_walls` using `wall_footprints` and `split_axes` (from starting_stock) to generate `wall_solids`
5. Execute `cut_openings` using `wall_solids` and `door_positions` to generate `walls_with_openings`
6. Verify `walls_with_openings` is present in confirmed inventory
7. Use `publish` only when all required outputs are confirmed

## Cautions
- Avoid cutting openings without resolved door positions
- Ensure wall_solids exist before cutting (may require extrusion)
- Verify metric_mosaic calibration for accurate scaling
- Reordering steps (e.g., extruding walls before resolving door positions) will void the candidate
- Single-use operations; repeating steps voids the only candidate

Current observations and environment feedback always override this skill.