# Build Floor Slabs for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for all enclosed rooms by leveraging room boundaries and wall network data, ensuring compliance with resource constraints and single-use processing rules.

## Possible Strategies
1. **Trace Rooms**: Identify room boundaries to define enclosed spaces.
2. **Weld Endpoints**: Create a coherent wall network from wall axes and intersections.
3. **Build Floor Slabs**: Use room boundaries and wall network to generate floor slabs for each room.

## Retrieved Lessons
- **dependency-fp01-r02**: Confirms that `build_floor_slabs` requires `room_boundaries` and `wall_network` as inputs.
- **building-floor-plan-model**: Guides sequential tool application, emphasizing prerequisite checks and resource management.

## Execution Checklist
1. **Trace Rooms** (`trace_rooms`): 
   - Ensure `room_boundaries` is available in the inventory.
   - Execute if `room_boundaries` are not already confirmed.
2. **Weld Endpoints** (`weld_endpoints`): 
   - Verify `wall_axes` and `split_axes` are present (from `extract_wall_axes` and `split_intersections`).
   - Execute if `wall_network` is not already confirmed.
3. **Build Floor Slabs** (`build_floor_slabs`): 
   - Confirm `room_boundaries` and `wall_network` are available.
   - Execute only if sufficient work units (≥1) and calls (≥1) remain.
4. **Publish** (`publish`): 
   - Validate `floor_slabs` is in the confirmed inventory.
   - Proceed only after all required outputs (`floor_slabs`) are confirmed.

## Cautions
- **Prerequisite Check**: Do not call `build_floor_slabs` without confirmed `room_boundaries` and `wall_network`.
- **Resource Management**: Monitor remaining work units and calls to avoid irreversible steps.
- **Single-Use Processing**: Avoid reusing completed tools (e.g., `calibrate_east_sheet`, `stitch_sheets`) after they’ve been executed.
- **Environment Feedback**: Override this skill if the inventory or resource constraints change unexpectedly.

Current observations and environment feedback always override this skill.