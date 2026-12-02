# Wall Openings Assembly Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls with all scheduled openings cut by following sequential processing steps from calibrated plans.

## Possible Strategies
1. Use existing `assembled_plan` to derive wall geometry
2. Extrude walls to create full-height solids
3. Resolve door positions in model coordinates
4. Cut openings in wall solids to produce final output

## Retrieved Lessons
- **Extrusion prerequisite**: `extrude_walls` must complete before `cut_openings` (dependency-fp04-r14)
- **Positioning dependency**: `resolve_door_positions` requires `wall_solids` (dependency-fp04-r19)
- **Inventory validation**: Starting stock includes `assembled_plan` and `source_sheets` (dependency-fp04-r16)
- **Sequential processing**: `cut_openings` depends on both `wall_solids` and `door_positions` (dependency-fp04-r12)

## Execution Checklist
1. **Confirm inputs**: Ensure `assembled_plan` is available (always true per starting stock)
2. **Extrude walls**: Execute `extrude_walls` to generate `wall_solids`
3. **Resolve positions**: Run `resolve_door_positions` to create `door_positions`
4. **Cut openings**: Apply `cut_openings` using `wall_solids` and `door_positions`
5. **Final verification**: Confirm `walls_with_openings` is in inventory before publishing

## Cautions
- Do not skip `resolve_door_positions` as it provides critical input for `cut_openings`
- Avoid repeating completed operations - each tool is single-use
- Ensure all required outputs are present before attempting to publish
- The sequence assumes starting stock contains necessary base geometry from `assembled_plan`

Current observations and environment feedback always override this skill.