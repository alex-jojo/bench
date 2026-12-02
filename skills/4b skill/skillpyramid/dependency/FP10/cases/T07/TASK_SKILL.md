# Cut Walls with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To deliver walls with all scheduled openings cut, leveraging available tools and starting stock to minimize calls and resources.

## Possible Strategies
1. **Confirm Wall Solids**: Check if `wall_solids` are in the starting stock. If not, use `extrude_walls` to generate them.
2. **Resolve Door Positions**: Use `resolve_door_positions` to ensure openings are correctly aligned with wall axes.
3. **Cut Openings**: Apply `cut_openings` to the wall solids using scheduled openings from `door_positions`.
4. **Publish**: Submit the final output once all artifacts are confirmed.

## Retrieved Lessons
- **cut_openings** directly produces `walls_with_openings` when applied to valid wall solids.
- **extrude_walls** generates `wall_solids` if not already available in the starting stock.
- **trace_rooms** is critical for defining room boundaries, which enable accurate wall placement and opening resolution.
- **resolve_door_positions** ensures openings are correctly located in model coordinates, validating the input for `cut_openings`.

## Execution Checklist
1. **Inspect Inventory**: Verify `wall_solids` are in the confirmed inventory. If missing:
   - Run `extrude_walls` to generate them.
2. **Resolve Door Positions**: Execute `resolve_door_positions` to align openings with wall axes.
3. **Cut Openings**: Apply `cut_openings` to the wall solids, using `door_positions` as input.
4. **Publish**: Use `publish` only when `walls_with_openings` is confirmed in the inventory and all resources are within limits.

## Cautions
- **Wall Solids Dependency**: Ensure `wall_solids` are available before cutting. Repeating `extrude_walls` is invalid.
- **Order Sensitivity**: `resolve_door_positions` must precede `cut_openings` to validate opening positions.
- **Resource Constraints**: Monitor `work_units` and `remaining_calls` to avoid exceeding limits.
- **Starting Stock Limits**: Do not assume `floor_slabs` or other unlisted outputs are present; rely only on explicitly listed tools and starting stock.

Current observations and environment feedback always override this skill.