# Cut Walls with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Modify walls to include all scheduled openings by executing the "cut_openings" tool after validating necessary inputs.

## Possible Strategies
1. Validate the availability of "wall_solids" and "door_positions". If missing, generate them through "extrude_walls" and "resolve_door_positions".
2. Execute "cut_openings" to produce "walls_with_openings".
3. Confirm completion by calling "publish" when all required outputs are in the inventory.

## Retrieved Lessons
- **dependency-fp01-r04**: "cut_openings" must be explicitly called to generate "walls_with_openings"; missing outputs void the candidate.
- **dependency-fp01-r01**: "resolve_door_positions" requires "wall_network" and "assembled_plan" to map openings to model coordinates.
- **dependency-fp01-r09**: "extrude_walls" and "resolve_door_positions" are prerequisites for "cut_openings" to ensure proper wall modeling.

## Execution Checklist
1. **Check inventory**: Confirm "wall_solids" and "door_positions" are available. If not:
   - Call `extrude_walls` to generate "wall_solids".
   - Call `resolve_door_positions` to generate "door_positions".
2. **Execute cutting**: Call `cut_openings` with validated inputs.
3. **Publish result**: Call `publish` only when "walls_with_openings" is confirmed in the inventory and no remaining calls are left.

## Cautions
- Missing "wall_solids" or "door_positions" will prevent "cut_openings" execution. Ensure all prerequisites are met.
- Resource constraints require minimizing redundant operations. Use "extrude_walls" only if "wall_solids" is missing.
- The "publish" tool can only be called when all required outputs are confirmed in the inventory.