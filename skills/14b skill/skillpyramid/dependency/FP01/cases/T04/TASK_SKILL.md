# Wall Opening Fabrication Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls with scheduled openings (`walls_with_openings`) by resolving door positions and cutting openings in extruded wall solids.

## Possible Strategies
1. Resolve door positions using the assembled plan
2. Extrude walls from the wall network to create full-height solids
3. Cut openings in the resulting wall solids
4. Publish when `walls_with_openings` is confirmed

## Retrieved Lessons
- **floor-plan-assembly-publication-workflow**: Confirms that door positioning depends on the assembled plan and must precede wall cutting operations
- **dependency-fp01-r11**: Validates that wall solid generation (extrude_walls) is a prerequisite for opening cuts
- **dependency-fp01-r04**: Demonstrates that `extrude_walls` must precede `cut_openings` in the processing sequence

## Execution Checklist
1. Confirm `assembled_plan` is available in starting_stock
2. Execute `resolve_door_positions` to locate openings in model coordinates
3. Execute `extrude_walls` using `wall_network` to generate `wall_solids`
4. Execute `cut_openings` with `wall_solids` and `door_positions` to produce `walls_with_openings`
5. Verify `walls_with_openings` appears in available_outputs
6. Use `publish` only when all required outputs are confirmed

## Cautions
- Do not attempt `cut_openings` without first generating `wall_solids`
- Ensure `resolve_door_positions` completes successfully before cutting
- Avoid reprocessing operations already present in starting_stock (e.g., skip `split_intersections` if `split_axes` is available)
- Publication requires explicit confirmation of `walls_with_openings` in inventory

Current observations and environment feedback always override this skill.