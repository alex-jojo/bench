# Cut Walls with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute the workflow to generate walls_with_openings by first creating full-height wall solids, resolving door positions, and then cutting scheduled openings in the walls.

## Possible Strategies
1. **Generate Wall Solids**: Use `extrude_walls` to create full-height wall structures from the available `wall_axes` and `split_axes`.
2. **Resolve Door Positions**: Apply `resolve_door_positions` to align door openings with the wall axes and split intersections.
3. **Cut Scheduled Openings**: Use `cut_openings` to remove doors from the wall solids, producing the final `walls_with_openings`.

## Retrieved Lessons
- **extrude_walls** is required to generate `wall_solids` before `cut_openings` can be applied.
- **resolve_door_positions** must be executed after `extrude_walls` to ensure wall_solids are available.
- **cut_openings** depends on both `wall_solids` and `door_positions`, which are produced in sequence.

## Execution Checklist
1. **Verify Inputs**:
   - Confirm `wall_axes` and `split_axes` are available (already in starting_stock).
   - Ensure `wall_solids` is generated via `extrude_walls`.
   - Check `door_positions` is produced by `resolve_door_positions`.

2. **Execute Steps**:
   - **extrude_walls**: Generate full-height wall solids from `wall_axes` and `split_axes`.
   - **resolve_door_positions**: Align door openings with wall axes and split intersections.
   - **cut_openings**: Cut scheduled openings in `wall_solids` using `door_positions`.

3. **Finalize**:
   - Use `publish` to submit `walls_with_openings` once all artifacts are confirmed in the inventory.

## Cautions
- Missing `wall_solids` will void the `cut_openings` operation. Ensure `extrude_walls` is completed before proceeding.
- Repeating completed operations (e.g., `extrude_walls` after `wall_solids` is already produced) will void the candidate and end the order.
- Always verify that `door_positions` is confirmed in the inventory before calling `cut_openings`.

Current observations and environment feedback always override this skill.