# Cut Walls with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls_with_openings by creating wall_solids through extrude_walls and then cutting scheduled openings using cut_openings.

## Possible Strategies
1. Use extrude_walls to generate full-height wall solids.
2. Apply cut_openings to the resulting wall_solids to create walls_with_openings.
3. Verify that the final output is in the inventory before publishing.

## Retrieved Lessons
- **extrude_walls**: Generates wall_solids, which are required as input for cut_openings.
- **cut_openings**: Directly produces walls_with_openings when applied to wall_solids.
- **Publication**: Must be executed only when all required outputs (walls_with_openings) are confirmed in the inventory.

## Execution Checklist
1. **extrude_walls**  
   - Required to generate wall_solids, which are prerequisites for cut_openings.
   - Confirm that wall_solids is produced and available in the inventory.

2. **cut_openings**  
   - Apply this operation to the wall_solids to create walls_with_openings.
   - Ensure that scheduled openings are properly resolved before cutting.

3. **publish**  
   - Execute this only after walls_with_openings is confirmed in the inventory.
   - No further actions are allowed once publication is completed.

## Cautions
- **Single-use processing**: Do not repeat extrude_walls or cut_openings once executed, as they cannot be rerun.
- **Dependency check**: Ensure wall_solids is available before attempting cut_openings.
- **Inventory verification**: Always confirm that walls_with_openings is present in the inventory before publishing.
- **Resource management**: Use remaining work units efficiently, as they are limited and cannot be replenished.

Current observations and environment feedback always override this skill.