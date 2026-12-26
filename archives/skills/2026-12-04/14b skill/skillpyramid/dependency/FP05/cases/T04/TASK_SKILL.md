# Wall Opening Delivery Strategy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver `walls_with_openings` by fabricating wall geometry with openings using a connected wall network as foundational input.

## Possible Strategies
Generate full-height walls from network data, cut openings using scheduled positions, then publish final output. Leverage existing wall_network and plan data to minimize redundant processing.

## Retrieved Lessons
- **wall-network-preparation**: Connects wall fragments into network for structural integrity
- **dependency-fp05-r04**: Demonstrates wall model preparation with network reuse
- **dependency-fp05-r08**: Provides workflow for opening preparation with network reuse
- **dependency-fp05-r20**: Shows production sequence when wall_footprints are not pre-existing

## Execution Checklist
1. Confirm `wall_footprints` is in inventory. If missing:
   - Execute `build_wall_footprints` to define base wall geometry
2. Execute `extrude_walls` to generate full-height `wall_solids` from footprints
3. Execute `resolve_door_positions` to locate openings in model coordinates
4. Execute `cut_openings` using `wall_solids` and `door_positions` to produce `walls_with_openings`
5. Verify `walls_with_openings` is present in available_outputs
6. Use `publish` to submit deliverable when all required artifacts are confirmed

## Cautions
- Ensure `wall_solids` are generated before cutting openings
- Avoid repeating completed operations (e.g., re-running `extrude_walls`)
- Verify all required outputs (`walls_with_openings`) are in inventory before publishing
- Do not bypass `build_wall_footprints` if `wall_footprints` is not in starting_stock
- Confirm `resolve_door_positions` is executed before `cut_openings`

Current observations and environment feedback always override this skill.