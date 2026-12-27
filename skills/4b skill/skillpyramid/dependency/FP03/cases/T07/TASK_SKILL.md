# Cut Walls with Scheduled Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls_with_openings by cutting scheduled openings in wall_solids using resolved door positions.

## Possible Strategies
1. **Extrude Walls**: Generate full-height wall_solids from wall footprints.
2. **Resolve Door Positions**: Align door openings with wall axes and split intersections.
3. **Cut Openings**: Use resolved door positions to create walls_with_openings.
4. **Publish**: Confirm all required artifacts are in the inventory before finalizing.

## Retrieved Lessons
- **dependency-fp03-r18**: Sequence of steps including `extrude_walls` and `cut_openings` must be executed in order.
- **dependency-fp03-r14**: `resolve_door_positions` is critical for aligning openings with wall structures.
- **dependency-fp03-r17**: Ensure `wall_axes` and `split_axes` are available before resolving door positions.
- **dependency-fp03-r09**: `extrude_walls` must precede `trace_rooms` and `build_floor_slabs` for structural integrity.

## Execution Checklist
1. **Check Inventory**: Verify `wall_solids` is available (from `extrude_walls`). If missing:
   - Execute `extrude_walls` using `wall_footprints` from starting_stock.
2. **Resolve Door Positions**:
   - Confirm `wall_axes` and `split_axes` are available (from `extract_wall_axes` and `split_intersections`). If missing:
     - Run `extract_wall_axes` and `split_intersections` to generate required axes.
   - Use `resolve_door_positions` to generate `door_positions`.
3. **Cut Openings**:
   - Execute `cut_openings` with `wall_solids` and `door_positions` to produce `walls_with_openings`.
4. **Publish**:
   - Ensure `walls_with_openings` is confirmed in the inventory.
   - Call `publish` to finalize the deliverable.

## Cautions
- **Input Dependencies**: Do not skip `extrude_walls` or `resolve_door_positions` as they are prerequisites for `cut_openings`.
- **Single-Use Tools**: Avoid re-running `extrude_walls` or `resolve_door_positions` after they’ve been completed.
- **Inventory Checks**: Always verify required outputs (e.g., `wall_solids`, `door_positions`) before proceeding.
- **Resource Limits**: Monitor remaining calls and work units to avoid exceeding constraints.

Current observations and environment feedback always override this skill.