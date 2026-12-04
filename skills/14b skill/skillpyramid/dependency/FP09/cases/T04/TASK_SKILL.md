# Cut Scheduled Wall Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `walls_with_openings` by extruding walls from the existing wall network and cutting openings using scheduled positions.

## Possible Strategies
1. Use `extrude_walls` on `wall_network` to generate `wall_solids` if not already present in starting_stock.
2. Use `resolve_door_positions` on `assembled_plan` to locate openings in model coordinates.
3. Apply `cut_openings` to `wall_solids` with `door_positions` to produce `walls_with_openings`.
4. Confirm all required outputs are in inventory before invoking `publish`.

## Retrieved Lessons
- **dependency-fp09-r05**: Cutting scheduled openings in walls requires `wall_solids` as input, which must be generated via `extrude_walls`.
- **dependency-fp09-r10**: Extruding walls is a prerequisite for opening operations; `wall_network` is required for this step.
- **process-structural-axes**: Wall network preparation enables structural operations; `assembled_plan` and `split_axes` are foundational for positioning.

## Execution Checklist
1. Confirm `wall_solids` exists in inventory. If not:
   - Use `extrude_walls` on `wall_network` to generate `wall_solids`.
2. Confirm `door_positions` exists in inventory. If not:
   - Use `resolve_door_positions` on `assembled_plan` to generate `door_positions`.
3. Apply `cut_openings` using `wall_solids` and `door_positions` to produce `walls_with_openings`.
4. Verify `walls_with_openings` is present in confirmed inventory.
5. Use `publish` to export the deliverable only when all required outputs are confirmed.

## Cautions
- Do not repeat operations already present in starting_stock (e.g., `assembled_plan`, `split_axes`, `wall_network`).
- Ensure `wall_solids` is generated before attempting `cut_openings`; irreversible if done in reverse order.
- `publish` must only be called when `walls_with_openings` is confirmed in inventory; partial outputs will void the candidate.

Current observations and environment feedback always override this skill.