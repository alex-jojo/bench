# Deliver Walls with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To deliver walls with all scheduled openings cut, ensuring the required output `walls_with_openings` is generated through sequential processing of wall preparation, opening resolution, and precise cutting.

## Possible Strategies
1. **Wall Preparation**: Use `extrude_walls` to generate full-height wall solids if not already available in the starting stock.
2. **Opening Resolution**: Apply `resolve_door_positions` to locate scheduled openings in model coordinates if not already resolved.
3. **Cutting Openings**: Execute `cut_openings` to modify walls and produce the final output `walls_with_openings`.

## Retrieved Lessons
- **cut_openings**: Directly produces `walls_with_openings` when `wall_solids` and `door_positions` are available.
- **extrude_walls**: Generates `wall_solids`, a prerequisite for `cut_openings`.
- **resolve_door_positions**: Locates openings in model coordinates, providing input for `cut_openings`.

## Execution Checklist
1. **Check Wall Solids Availability**:  
   - If `wall_solids` is not in `available_outputs`, run `extrude_walls` to generate it.
2. **Check Door Positions Availability**:  
   - If `door_positions` is not in `available_outputs`, run `resolve_door_positions` to generate it.
3. **Execute Cut Openings**:  
   - Run `cut_openings` to produce `walls_with_openings` using the available `wall_solids` and `door_positions`.
4. **Confirm Output**:  
   - Verify `walls_with_openings` is present in `available_outputs` with sufficient work units and calls remaining.
5. **Publish**:  
   - Use `publish` to export the deliverable only when all required artifacts are confirmed in the inventory.

## Cautions
- **Avoid Repeating Operations**: Do not rerun `extrude_walls` or `resolve_door_positions` if their outputs are already confirmed in the inventory.
- **Input Availability**: Ensure `wall_solids` and `door_positions` are available before executing `cut_openings`.
- **Resource Management**: Monitor work units and calls to avoid exceeding limits during processing.
- **Final Verification**: Confirm `walls_with_openings` is in `available_outputs` before using `publish`; incomplete steps invalidate the submission.

Current observations and environment feedback always override this skill.