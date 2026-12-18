# Wall Openings Assembly Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls with scheduled openings through sequential extrusion, door position resolution, and cutting operations.

## Possible Strategies
1. Extrude walls from assembled_plan to create wall_solids
2. Resolve door positions relative to wall geometry
3. Cut openings in wall solids using resolved door positions
4. Validate completion of walls_with_openings

## Retrieved Lessons
- **Extrusion First**: `extrude_walls` must precede `resolve_door_positions` (dependency-fp12-r09)
- **Ordered Operations**: `cut_openings` requires both `wall_solids` and `door_positions` (dependency-fp12-r02)
- **Final Verification**: `publish` needs `walls_with_openings` in inventory (dependency-fp12-r20)

## Execution Checklist
1. **Check Prerequisites**: Confirm `assembled_plan` is available (starting stock)
2. **Extrude Walls**: Execute `extrude_walls` to produce `wall_solids`
3. **Resolve Positions**: Run `resolve_door_positions` to calculate `door_positions`
4. **Cut Openings**: Apply `cut_openings` to `wall_solids` using `door_positions`
5. **Verify Output**: Confirm `walls_with_openings` appears in `available_outputs`
6. **Submit Deliverable**: Use `publish` when all requirements are met

## Cautions
- Requires valid `assembled_plan` as foundation
- Missing `wall_solids` or `door_positions` will block subsequent steps
- Single-use tools - repeating operations voids workflow
- Ensure all required outputs are present before submission

Current observations and environment feedback always override this skill.