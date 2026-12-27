# Floor Slab Generation for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room using existing spatial data and structural outputs.

## Possible Strategies
1. **Trace Rooms**: Use available wall axes to identify enclosed room boundaries.
2. **Build Floor Slabs**: Construct floor slabs based on traced room boundaries.
3. **Publish**: Confirm the deliverable is complete and accepted.

## Retrieved Lessons
- **Sequential Wall/Door Processing**: Requires tracing rooms first to establish boundaries before constructing slabs.
- **Resource Management**: Ensure no redundant processing is performed on already completed operations.

## Execution Checklist
1. **Check Inventory**: Confirm `wall_axes` and `wall_network` are available from starting stock.
2. **Trace Rooms**: Run `trace_rooms` to generate `room_boundaries` if not already present.
3. **Build Floor Slabs**: Execute `build_floor_slabs` using `room_boundaries` as input.
4. **Publish**: Use `publish` to finalize the deliverable when `floor_slabs` are confirmed in the inventory.

## Cautions
- Avoid repeating already completed operations (e.g., `weld_endpoints` is already in starting stock).
- Verify that all required spatial data (`wall_axes`, `room_boundaries`) is present before initiating floor slab construction.
- Ensure `metric_mosaic` from starting stock is valid for final calibration if needed, though it is not required for this task.

Current observations and environment feedback always override this skill.