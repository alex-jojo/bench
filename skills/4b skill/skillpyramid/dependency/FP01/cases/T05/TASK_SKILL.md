# Resolve Wall Openings Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve scheduled openings in walls to produce the required output 'walls_with_openings' by executing sequential processing steps.

## Possible Strategies
1. **Weld Endpoints**: Generate wall_network from available wall_axes and split_axes.
2. **Extrude Walls**: Create wall_solids from wall_network.
3. **Resolve Door Positions**: Map openings to model coordinates using wall_network and assembled_plan.
4. **Cut Openings**: Apply openings to wall_solids to produce walls_with_openings.

## Retrieved Lessons
- **Dependency-fp01-r04**: The required output 'walls_with_openings' must be explicitly generated via 'cut_openings'.
- **Dependency-fp01-r01**: 'resolve_door_positions' requires 'wall_network' and 'assembled_plan'.
- **Dependency-fp01-r09**: Sequential execution of 'weld_endpoints' → 'extrude_walls' → 'resolve_door_positions' → 'cut_openings' is critical.

## Execution Checklist
1. **Check wall_network availability**: 
   - If not present, call `weld_endpoints` (requires split_axes and wall_axes from starting_stock).
2. **Check wall_solids availability**: 
   - If not present, call `extrude_walls` (requires wall_network from step 1).
3. **Check door_positions availability**: 
   - If not present, call `resolve_door_positions` (requires wall_network and assembled_plan from starting_stock).
4. **Check walls_with_openings availability**: 
   - If not present, call `cut_openings` (requires wall_solids from step 2 and door_positions from step 3).

## Cautions
- Missing any prior step (weld_endpoints, extrude_walls, resolve_door_positions) will prevent cut_openings from executing successfully.
- Ensure all required inputs (e.g., wall_network, wall_solids, door_positions) are confirmed in the inventory before proceeding.
- Publication is only valid when 'walls_with_openings' is explicitly generated and confirmed in the inventory.

Current observations and environment feedback always override this skill.